#!/usr/bin/env python3
"""후보 MCP를 실제로 두드려 판정값을 만든다 (2026-08-18, D-2026W34-21/22).

**목록이 못 하는 일이 이것 하나다.** 남의 목록은 "있다"만 말한다. 우리는 "지금 되냐"를 잰다.
실측 계기: 대표 한국 목록 57개 중 살아있는 것이 23개(40%)뿐인데 목록은 그걸 표시하지 않았다.

재는 것 (D-2026W34-22 신뢰 규약 — 결과 보기 전에 고정, 사후 변경 금지):
  reachable    원격 서버에 JSON-RPC `tools/list`를 실제로 보낸다. 200이면 살아 있다.
  tool_count   응답에 도구가 몇 개 들어 있나. 0개면 껍데기다.
  latency_ms   그 한 번의 왕복. 리랭커에서 배웠듯 느린 의존은 없느니만 못하다.
  needs_key    키 없이 되는가. **우리가 지는 항목이 아니라 이기는 항목이라 더 조심해서 잰다.**
  installable  패키지가 실제로 배포돼 있나(npm/PyPI). 저장소만 있고 설치 못 하는 것이 많다.
  alive        저장소 최종 푸시·archived.

**우리가 불리한 항목도 같이 싣는다**(D-2026W34-22 ②, PROTOCOL.md ②):
  self_hosting  남이 자기 것으로 띄울 수 있나 — packaged / source_only / unknown
  license       GitHub이 인정한 SPDX. 저장소를 못 읽으면 '없음'이 아니라 '못 봄'이다
  paid_disclosed 유료 게이트를 스스로 공시하나 — 지금 공시하는 서버는 우리뿐이다
유리한 축만 재면 그 순위는 광고지 판정이 아니다. 축은 **결과를 보기 전에** PROTOCOL.md에
고정했고, 게시된 축과 그 문서가 어긋나면 tests/test_trust_protocol.py가 실패한다.

  `self_hostable`은 2026-08-21에 `self_hosting`으로 교체됐다 — 이름은 셀프호스팅인데
  실제로 재던 것은 "레지스트리에 배포 패키지가 선언돼 있나"였다. 옛 필드는 남의 재계산이
  깨지지 않게 남겨 두되 뜻이 달랐다는 주석을 값 옆에 박는다(개정 이력=PROTOCOL.md).

예의: 서버당 `tools/list` 1회, 사이에 간격을 두고, User-Agent로 우리를 밝힌다. 남의 서버를
두드리는 일이니 정체를 숨기지 않는다(기치 3절 상생).
  **같은 호스트는 한 번에 하나다**(2026-12-21). 서로 다른 호스트는 동시에 최대 `WORKERS`곳을
  잰다 — 어느 한 서버의 부하도 늘지 않는다. 같은 호스트의 서버들은 한 줄(lane)에 묶여 종전처럼
  한 건씩, 호출 사이 간격(PAUSE·웜 0.4초·재시도 3초)도 그대로다. 타임아웃·판정 기준은 불변.

실행: python3 measure.py            (상한 없음 = 모집단 전수. 정규 회차는 이것만 쓴다)
      python3 measure.py --dry-run  (모집단과 상한 판정만 찍고 원격 호출 없이 끝난다)
      python3 measure.py --limit N --allow-truncate  (수동 디버그 전용 — 게시용 아님)
"""
import argparse
import bisect
import collections
import concurrent.futures
import http.client
import ipaddress
import json
import re
import socket
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date as _date, datetime, timedelta, timezone

# 같은 명단을 두 번 적지 않는다 — 추출 쪽이 정본이고 측정 쪽은 그물이다.
import enrich
import population
from enrich import NOT_A_SERVER_PKG

UA = "sallim-mcp-index/0.1 (+https://github.com/sallim-app; measuring MCP availability)"
TIMEOUT = 15
MAX_BODY = 8 * 1024 * 1024   # 폭주 방어 상한. 걸리면 숨기지 않고 공시한다.
PAUSE = 1.0
# **서로 다른 호스트를 동시에 몇 곳까지 재나**(2026-12-21). 같은 호스트는 늘 한 번에 하나다
# (아래 run_lanes). 8의 근거(2026-12-20 measured.json 분해): 원격 측정 줄 전체 합 ≈1,884초 중
# 가장 긴 줄이 apick.app 309건 ≈637초다 — 그 줄은 예의상 직렬이라 벽시계의 바닥이고, 나머지
# ≈1,247초를 N-1 줄이 나눠 그 바닥 안에 끝내려면 N≥3이면 된다. 주당 170~310건 증가분은 대부분
# 새 호스트라 8로 여유를 둔다. 자원: 일꾼 하나가 동시에 쥐는 소켓 ≤2(SSE 스트림+POST), 응답
# 본문 상한 MAX_BODY 8MB → 최악 64MB 남짓으로 mem-guard 기본 상한(3G) 안이다.
WORKERS = 8
# 레지스트리 호스트 — 패키지 축은 서버가 아니라 이 둘을 친다. 각각 동시 1(아래 _host_gate).
REGISTRY_HOSTS = {"npm": "registry.npmjs.org", "pypi": "pypi.org", "python": "pypi.org"}

# 측정 시점은 **잰 날**이지 문서를 뽑은 날이 아니다 (2026-08-21, T-2026W34-109).
# 종전에는 render_readme.py가 `datetime.now()`를 "마지막 측정"으로 게시했다 — 재측정 없이
# 문서만 다시 뽑아도 게시된 측정일이 소리 없이 오늘로 밀렸다. 남의 목록에서 우리가 잡아내는
# 종류의 부정직 공시라 산출물에 날짜를 박고 렌더는 그것만 읽게 한다.
# 시각대는 KST — 측정 지점이 한국이고 README도 그렇게 밝힌다(UTC로 찍으면 새벽 런이 하루 밀린다).
KST = timezone(timedelta(hours=9))


def measured_today() -> str:
    """측정을 수행한 날(KST, YYYY-MM-DD)."""
    return datetime.now(KST).strftime("%Y-%m-%d")


# ── MCP 전송 규격을 지키는 두드리개 ─────────────────────────────────────────
# 2026-09-03, T-2026W35-119. **종전 두드리개는 세션도 열지 않고 `tools/list`를 생짜로
# 던졌다.** 그래서 규격을 지키는 서버가 우리를 거절한 것을 우리는 "응답 없음"으로 적어
# 대외로 공시했다 — 우리가 못 본 것을 남의 사망으로 옮겨 적은 것이고, 기치 ②(못 봄 ≠ 없음)를
# 우리가 정확히 어긴 자리다. fresh-eyes 검수 2026-08-29가 짚었고 넷을 고쳤다.
#
#   ① `initialize` + `notifications/initialized` 핸드셰이크를 먼저 한다
#   ② POST 307/308을 method·body를 보존한 채 따라간다 — 파이썬 urllib은 POST에서 안 따라간다
#   ③ 구 HTTP+SSE 전송(GET + `Accept: text/event-stream` → `endpoint` 이벤트)을 시도한다
#   ④ 4xx를 사망으로 읽지 않는다 — 405·406·415·400은 **전송 방식이 틀렸다**는 신호다
#
# 규격 정본 = modelcontextprotocol.io/specification/2025-11-25 의 basic/lifecycle ·
# basic/transports (context7 조회 2026-09-03). 추측으로 쓰지 않았다.
PROTOCOL_VERSION = "2025-06-18"   # 서버가 다른 버전을 내밀면 그쪽으로 맞춘다
CLIENT_NAME = "sallim-mcp-index"
CLIENT_VERSION = "0.2"
REDIRECT_CODES = (301, 302, 303, 307, 308)
MAX_REDIRECTS = 4
# **전송 방식이 틀렸다는 신호이지 서버가 죽었다는 신호가 아니다.** 이 코드들을 보면
# 다른 전송으로 한 번 더 물어본다.
TRANSPORT_MISMATCH = (400, 404, 405, 406, 415, 501)
SSE_TIMEOUT = 8
SSE_READ_MAX = 64 * 1024

# ── 판정 어휘 — 세 갈래 (T-2026W35-119) ────────────────────────────────────
# 두드려서 못 받은 것을 '죽음'이라 쓰지 않는다. 우리가 못 본 것과 그쪽이 없는 것은 다르다.
LIVE = "live"              # 살아있음 확인 — MCP 응답을 실제로 받았다
UNVERIFIED = "unverified"  # 확인 못 함 — 우리 호출로는 확인이 안 됐다. 죽었다는 뜻이 아니다
DOWN = "down"              # 죽음 확인 — 호스트 자체가 없다는 직접 증거가 있다
#                            (또는 운영자가 응답으로 이 주소의 운영 종료를 알렸다 — 아래 retirement_notice)
STATUS_LABEL = {LIVE: "살아있음 확인", UNVERIFIED: "확인 못 함", DOWN: "죽음 확인"}
# '죽음 확인'을 붙일 자격이 있는 증거는 이것뿐이다 — 이름이 DNS에 **영구히** 없거나, 포트가
# 연결을 거부했거나. 타임아웃·TLS 오류·4xx·5xx는 전부 '확인 못 함'이다(우리 쪽일 수 있다).
# **"Temporary failure in name resolution"(EAI_AGAIN)은 증거가 아니다**(codex 사후 재검증
# T-2026W42-10) — 우리 리졸버가 그 순간 답을 못 받았다는 뜻이지 이름이 없다는 뜻이 아니다.
# 종전엔 이것도 '죽음 확인'으로 묶어 우리 DNS가 흔들린 회차에 남의 서버에 사망을 공시할 수
# 있었다. 못 봄 ≠ 없음. 판정 함수는 이것 하나이고 render_readme.status_of도 이걸 부른다.
DNS_GONE_SIGNS = ("Name or service not known", "nodename nor servname",
                  "No address associated")
REFUSED_SIGNS = ("Connection refused", "ConnectionRefusedError")
DNS_TRANSIENT_SIGNS = ("Temporary failure in name resolution",)
DOWN_SIGNS = DNS_GONE_SIGNS + REFUSED_SIGNS


def _down_evidence(err: str) -> str:
    """이 오류가 '죽음 확인'을 붙일 자격이 있나. 있으면 사유를, 없으면 빈 문자열."""
    if not err or any(s in err for s in DNS_TRANSIENT_SIGNS):
        return ""
    if any(s in err for s in DNS_GONE_SIGNS):
        return "DNS에 그 이름이 없다 — 호스트가 사라졌다"
    if any(s in err for s in REFUSED_SIGNS):
        return "연결이 거부됐다 — 그 포트에 아무것도 없다"
    return ""


def _request(url: str, *, method: str = "POST", body: bytes | None = None,
             headers: dict | None = None, timeout: int = TIMEOUT, _depth: int = 0,
             _t0: float | None = None) -> dict:
    """한 번의 HTTP. **리다이렉트를 직접 따라간다.**

    파이썬 urllib의 기본 리다이렉트 핸들러는 POST에 대해 307·308을 따라가지 않고
    HTTPError로 올린다. 종전 코드는 그 예외를 그대로 받아 `HTTP 307`을 증상으로 적었다 —
    서버는 "옮긴 자리는 여기"라고 정확히 알려준 것인데 우리가 안 간 것이다(실측:
    contract.naru.build는 308, dartpoint.ai는 307).
    """
    t0 = _t0 if _t0 is not None else time.monotonic()
    hdrs = {"User-Agent": UA, **(headers or {})}
    req = urllib.request.Request(url, data=body, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            # **자르지 않는다.** 20,000자로 자르던 초판은 도구 설명이 긴 서버(우리 것 포함)의
            # JSON을 반토막 내고 파싱에 실패해 "도구 ?개"로 보고했다 — 우리가 제품에서 금지하는
            # 조용한 절단을 측정기가 저지른 것이다(2026-08-18, 우리 서버 대조로 발견).
            # 상한은 폭주 방어용으로만 두고, 걸리면 값으로 공시한다.
            incomplete = None
            try:
                body_b = r.read(MAX_BODY + 1)
            except http.client.IncompleteRead as e:
                # **받은 만큼은 버리지 않는다(2026-11-04, IN-0b3d6746717d).** 상대가 200 머리를
                # 보내고 청크 스트림을 끝맺지 않은 채 끊으면(실측 emceeKim/korea-finance-mcp:
                # HTTP/1.1은 IncompleteRead, HTTP/2는 INTERNAL_ERROR) 종전엔 예외가 그대로 새어
                # 호출기가 트레이스백으로 죽었고 '우리 호출 실패'로 적혔다. 그건 우리 쪽 실패가
                # 아니라 **상대 응답 절단**이다 — 부분 수신분과 함께 그 사실을 값으로 공시한다.
                body_b = e.partial or b""
                incomplete = {"received_bytes": len(body_b),
                              "expected": e.expected}
            raw = body_b.decode("utf-8", "replace")
            out = {"status": r.status, "ms": int((time.monotonic() - t0) * 1000),
                   "raw": raw, "url": url,
                   "headers": {k.lower(): v for k, v in r.headers.items()},
                   "body_truncated": len(raw) > MAX_BODY}
            if incomplete is not None:
                out["body_incomplete"] = incomplete
            return out
    except urllib.error.HTTPError as e:
        hh = {k.lower(): v for k, v in (e.headers or {}).items()}
        raw = e.read().decode("utf-8", "replace")[:2000]
        loc = hh.get("location")
        if e.code in REDIRECT_CODES and loc and _depth < MAX_REDIRECTS:
            nxt = urllib.parse.urljoin(url, loc)
            # 303만 GET으로 바꾼다(규격). 307·308은 method·body 보존이 규격 요구사항이고
            # 301·302도 MCP 엔드포인트에서는 보존하는 편이 옳다 — 브라우저 관행을 따라
            # GET으로 바꾸면 POST-only 엔드포인트에서 405를 받는다.
            out = _request(nxt, method=("GET" if e.code == 303 else method),
                           body=(None if e.code == 303 else body),
                           headers=headers, timeout=timeout, _depth=_depth + 1, _t0=t0)
            out["redirected_from"] = url
            out["redirect_code"] = e.code
            return out
        return {"status": e.code, "ms": int((time.monotonic() - t0) * 1000),
                # **그쪽 해명을 버리지 않는다.** 종전엔 상태코드만 남기고 서버가 보낸 오류
                # 본문을 버렸다 — 400의 사유가 그 안에 있는데도.
                "raw": raw, "url": url, "headers": hh}
    except (urllib.error.URLError, socket.timeout, OSError, UnicodeError) as e:
        # **UnicodeError까지 여기서 받는다(2026-09-14).** 주소 하나가 회차 전체를 죽였다 —
        # README 자리표시자 `https://내도메인.vercel.app/api/mcp`(jjmcpa93-design/g2b-bid-mcp)에서
        # urllib이 Host 헤더를 latin-1로 넣다 UnicodeEncodeError를 올렸고, 그것은 OSError가
        # 아니라 404건 중 259번째에서 프로세스를 끝냈다(measured.json은 한 줄도 안 쓰였다).
        # 남의 주소 하나가 우리 측정을 통째로 멈추게 두지 않는다 — 다른 전송 실패와 같은 자리에
        # 적고, 그 주소가 애초에 두드릴 자격이 없다는 판정은 아래 PLACEHOLDER가 따로 한다.
        return {"status": None, "ms": int((time.monotonic() - t0) * 1000),
                "raw": "", "url": url, "headers": {},
                "error": f"{type(e).__name__}: {e}"[:160]}


def _jsonrpc(url: str, payload: dict, *, session: str | None = None,
             protocol: str | None = None, timeout: int = TIMEOUT) -> dict:
    """Streamable HTTP POST 한 방. 규격이 요구하는 헤더를 전부 붙인다."""
    hdrs = {"Content-Type": "application/json",
            "Accept": "application/json, text/event-stream"}
    if session:
        hdrs["Mcp-Session-Id"] = session
    if protocol:
        hdrs["MCP-Protocol-Version"] = protocol
    return _request(url, method="POST", body=json.dumps(payload).encode(),
                    headers=hdrs, timeout=timeout)


def _post_jsonrpc(url: str, method: str) -> dict:
    """세션 없이 메서드 하나만 던지는 옛 경로. **규격 미준수라 회귀 대조용으로만 남긴다.**

    지우지 않는 이유는 고친 두드리개가 실제로 더 많이 살려내는지를 같은 코드에서
    대조할 수 있어야 하기 때문이다(tests/test_mcp_probe.py).
    """
    return _jsonrpc(url, {"jsonrpc": "2.0", "id": 1, "method": method, "params": {}})


def tool_specs(tools: list) -> list:
    """호출에 필요한 최소 스키마만 남긴다.

    지금까지 tools 배열을 받아 집계(_tool_quality)만 내고 **버렸다**. 그래서 "도구 47종"까지
    재놓고 정작 그 도구를 부를 수 없었다 — 어떤 인자가 필요한지 모르니까(2026-08-19).
    설명은 **앞 200자만** 남긴다. 처음엔 통째로 뺐는데(2026-08-19) 축③(조인·계산을 주는가,
    value_add.py)이 도구 이름만 보고 판정하게 됐다. 이름은 관례라 `check_price_adjustment`
    (룰 계산)와 `check_email_valid`(단일 필드 조회)가 안 갈린다 — 그 둘을 가르는 문장이
    설명에 있는데 우리가 버렸다. 전문이 아니라 앞부분만 남기면 크기는 유지되고 판정 근거는
    돌아온다. **이미 수집된 schemas/tools.json에는 설명이 없다** — 다음 주간 측정 회차부터
    채워지고, 그때까지 축③은 이름만 본 판정임을 값으로 공시한다(`desc_captured`).
    """
    out = []
    for t in tools:
        sch = t.get("inputSchema") or {}
        ann = t.get("annotations") or {}
        d = (t.get("description") or "").strip()
        out.append({"name": t.get("name"),
                    "required": list(sch.get("required") or []),
                    "props": list((sch.get("properties") or {}).keys())[:12],
                    "read_only": bool(ann.get("readOnlyHint")),
                    "desc": d[:200],
                    # 조용히 자르지 않는다 — 잘랐으면 잘랐다고 값으로 말한다(기치 ②)
                    **({"desc_truncated": True} if len(d) > 200 else {})})
    return out


def _tool_quality(tools: list) -> dict:
    """**도메인 지식 없이 잴 수 있는 품질** — 기치 ②(인식 경계 계약)의 측정 가능한 부분.

    "좋은 서버인가"에서 **도메인 정확성은 우리가 전 분야에서 판정할 수 없다.** 부동산·
    공공계약은 정답을 알지만 의료·교통은 모른다. 모르면서 점수를 매기면 우리가 경계하는
    '그럴듯한 요약'을 우리가 생산하는 것이다. 그래서 그건 재지 않고 그렇다고 공시한다.

    대신 **분야와 무관하게** 잴 수 있는 것이 있다: 이 서버가 자기를 LLM에게 제대로
    설명하는가. 설명이 없거나 스키마가 없으면 모델은 그 도구를 언제 어떻게 쓸지 모르고,
    그러면 데이터가 아무리 정확해도 답에 도달하지 못한다. 어노테이션(readOnlyHint 등)이
    없으면 클라이언트가 안전하게 다룰 수 없다(비대화 codex가 자동 취소하는 실측 사례가 있다).

    전부 `tools/list` 한 번에 이미 들어 있는 값이다 — 남의 서버에 추가 부담을 주지 않는다.
    """
    n = len(tools)
    if not n:
        return {}
    # **남의 서버 하나가 규격을 어겨도 전체 측정이 죽으면 안 된다**(codex 교차검증 2026-08-19).
    # tools 원소가 dict가 아닌 서버가 하나만 있어도 여기서 AttributeError로 233건이 통째로
    # 중단됐다. 걸러내되 **몇 개를 걸렀는지 값으로 공시한다** — 조용히 줄이면 우리가 제품에서
    # 금지하는 그 절단이다.
    bad = [t for t in tools if not isinstance(t, dict)]
    tools = [t for t in tools if isinstance(t, dict)]
    if not tools:
        return {"malformed": len(bad), "note": "도구 항목이 전부 규격 이탈이라 품질을 못 쟀다"}
    n = len(tools)
    desc = sorted(len(t.get("description") or "") for t in tools)

    def pct(f) -> int:
        return round(100 * sum(1 for t in tools if f(t)) / n)

    return {
        **({"malformed": len(bad)} if bad else {}),   # 조용히 줄이지 않는다 — 걸렀으면 공시한다
        "described_pct": pct(lambda t: len(t.get("description") or "") >= 20),
        "desc_median": desc[n // 2],
        "input_schema_pct": pct(lambda t: ((t.get("inputSchema") or {}).get("properties"))),
        "output_schema_pct": pct(lambda t: t.get("outputSchema")),
        "annotated_pct": pct(lambda t: t.get("annotations")),
        "readonly_pct": pct(lambda t: (t.get("annotations") or {}).get("readOnlyHint")),
    }


def _rpc_messages(raw: str) -> list:
    """SSE(`data: {...}`)와 순수 JSON 둘 다에서 JSON-RPC 메시지를 뽑는다."""
    out = []
    for chunk in ([raw] + [ln[5:].strip() for ln in raw.splitlines()
                           if ln.startswith("data:")]):
        try:
            d = json.loads(chunk)
        except (ValueError, TypeError):
            continue
        if isinstance(d, dict):
            out.append(d)
    return out


def _rpc_result(raw: str) -> dict | None:
    """`result`가 든 첫 메시지. 없으면 None(= JSON-RPC 응답을 못 읽었다)."""
    for d in _rpc_messages(raw):
        if isinstance(d.get("result"), dict):
            return d["result"]
    return None


def _tools_from(raw: str) -> list | None:
    """`tools/list` 응답에서 도구 배열을 꺼낸다. **목록을 그대로 돌려준다** —
    개수만 세고 버리면 품질 지표를 다시 받으러 가야 한다(남의 서버에 두 번 묻는 셈)."""
    for d in _rpc_messages(raw):
        tools = ((d.get("result") or {}).get("tools"))
        if isinstance(tools, list):
            return tools
    return None


_BEARER_SCHEME = re.compile(r'(?:^|,)\s*bearer(?:\s|,|$)', re.I)
_QUOTED = re.compile(r'"(?:[^"\\]|\\.)*"')
_KNOWN_SCHEMES = {k.lower(): k for k in ("Basic", "Digest", "Negotiate", "NTLM", "HOBA", "Mutual", "AWS4-HMAC-SHA256")}
_AUTH_TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9!#$%&'*+.^_`|~-]{0,19}")


def _unquote_challenges(h: str) -> str:
    """따옴표 값을 비워 둔다 — `realm="Proxy, Bearer login"`의 쉼표·낱말을 도전 구분자로 읽지 않게."""
    return _QUOTED.sub('""', h or "")


def _auth_hdr_desc(r: dict) -> str:
    """MCP 인증 벽이 아니라고 본 응답의 헤더 사정을 사실대로 — 헤더가 있는데 '없음'이라 쓰지 않는다."""
    h = ((r.get("headers") or {}).get("www-authenticate") or "").strip()
    if not h:
        return "WWW-Authenticate 없음"
    # 방식명은 **알려진 방식일 때만** 우리 표기로 옮긴다 — 서버가 보낸 문자열을 공개 문구에 복사하지 않는다(predeploy codex).
    m = _AUTH_TOKEN.match(_unquote_challenges(h).lstrip(" ,\t"))
    name = _KNOWN_SCHEMES.get(m.group(0).lower()) if m and len(m.group(0)) < 20 else None
    rest = _unquote_challenges(h).lstrip(" ,\t")[len(m.group(0)):] if m else ""
    if name and (not rest or rest[0] in " \t,"):
        return f"WWW-Authenticate가 Bearer가 아닌 {name} 방식"
    return "WWW-Authenticate가 Bearer 도전이 아님"


def mcp_auth_wall(r: dict) -> bool:
    """401/403이 **MCP 서버의 인증 벽**인가, 앞단(CDN·WAF)의 차단 페이지인가.

    PROTOCOL은 `live` = 'MCP 응답을 실제로 받았다'다. 종전엔 initialize의 401/403을 본문·헤더
    검사 없이 살아있음·키 필요로 쳐서, Cloudflare WAF의 HTML 'Access Restricted' 403
    (WWW-Authenticate 없음·JSON-RPC 아님, `com.empresskorea/kbeauty-agent-commons`)까지
    '살아있음 확인·인증 필요'로 게시했다(2026-12-11 야간 감사). MCP 인증 벽의 표지는 둘이다:
    ①`WWW-Authenticate` 헤더(MCP 인가 규격의 `Bearer resource_metadata=…` 등)
    ②JSON-RPC 오류 본문(예: `{"jsonrpc":"2.0","error":{"code":-32001,…}}`, SSE `data:` 포함).
    둘 다 없으면 MCP 응답을 받은 것이 아니므로 '확인 못 함'이다 — 죽었다는 뜻도 아니다.
    """
    # 헤더는 **Bearer** 도전만 센다 — MCP 인가 규격이 쓰는 방식이고, 앞단 프록시의
    # `Basic realm=…`은 MCP 서버가 응답했다는 표지가 아니다(predeploy codex 2026-12-11).
    # 인증 **방식** 자리만 본다 — 헤더 맨 앞이나 쉼표 뒤의 첫 낱말. 매개변수 값 속 낱말
    # (`Basic realm="Bearer Proxy"`)을 Bearer 도전으로 읽지 않는다(predeploy codex debt afc8a96c).
    if _BEARER_SCHEME.search(_unquote_challenges((r.get("headers") or {}).get("www-authenticate") or "")):
        return True
    for d in _rpc_messages(r.get("raw") or ""):
        # 일반 HTTP API의 `{"error":{"code":401}}`는 JSON-RPC가 아니다 — `jsonrpc: "2.0"`이나
        # JSON-RPC 예약 오류 코드 구간(-32768…-32000)이 있을 때만 MCP 본문으로 본다.
        err = d.get("error")
        code = err.get("code") if isinstance(err, dict) else None
        if d.get("jsonrpc") == "2.0" or (type(code) is int and -32768 <= code <= -32000):
            return True
    return False


def _handshake(url: str, timeout: int = TIMEOUT) -> tuple[dict | None, dict]:
    """`initialize` → `notifications/initialized`. `(세션정보, 원응답)`.

    **이것이 없으면 규격을 지키는 서버는 우리를 거절한다.** 실측 2026-09-03:
    mcp.finlab.finance는 생짜 `tools/list`에 HTTP 400을 주고, 같은 주소가 `initialize`에는
    200 + serverInfo를 준다. 우리는 그 400을 "응답 없음"으로 공시하고 있었다.
    """
    r = _jsonrpc(url, {"jsonrpc": "2.0", "id": 1, "method": "initialize",
                       "params": {"protocolVersion": PROTOCOL_VERSION,
                                  "capabilities": {},
                                  "clientInfo": {"name": CLIENT_NAME,
                                                 "version": CLIENT_VERSION}}},
                 timeout=timeout)
    if r.get("status") not in (200, 202):
        return None, r
    res = _rpc_result(r.get("raw") or "")
    if res is None:
        return None, r
    # 리다이렉트를 따라갔으면 **이어지는 요청도 옮긴 자리로** 보낸다. 세션은 그쪽에 있다.
    sess = {"endpoint": r.get("url") or url,
            "session_id": (r.get("headers") or {}).get("mcp-session-id"),
            "protocol": res.get("protocolVersion") or PROTOCOL_VERSION,
            "server_info": res.get("serverInfo") or {},
            "instructions": res.get("instructions") if isinstance(res.get("instructions"), str) else ""}
    # 규격상 초기화 완료 통지가 뒤따라야 세션이 열린다. 응답은 202(본문 없음)가 정상이라
    # 결과를 판정에 쓰지 않는다 — 실패해도 tools/list를 시도해 본다.
    _jsonrpc(sess["endpoint"],
             {"jsonrpc": "2.0", "method": "notifications/initialized"},
             session=sess["session_id"], protocol=sess["protocol"], timeout=timeout)
    return sess, r


def _probe_streamable(url: str) -> dict:
    """현행 Streamable HTTP 전송으로 두드린다. 핸드셰이크 → tools/list."""
    sess, r0 = _handshake(url)
    base = {"transport": "streamable-http", "http": r0.get("status"),
            "ms": r0.get("ms"), "raw": r0.get("raw") or "",
            "error": r0.get("error"), "url": r0.get("url") or url,
            "redirected_from": r0.get("redirected_from"),
            "body_truncated": r0.get("body_truncated")}
    if sess is None:
        # 인증 벽은 **살아있음의 증거다** — 키가 없어 도구 목록을 못 볼 뿐이다.
        # 단 **MCP 서버가 세운 벽일 때만**이다(2026-12-11 야간 감사, 다음 주간 회차 2026-12-13부터).
        if r0.get("status") in (401, 403):
            if mcp_auth_wall(r0):
                return {**base, "ok": True, "needs_key": True, "tool_count": None,
                        "why": "인증 필요 — 키 없이는 도구 목록도 못 본다"}
            ctype = ((r0.get("headers") or {}).get("content-type") or "").split(";")[0].strip()
            return {**base, "ok": False,
                    "why": (f"HTTP {r0.get('status')} — 인증 요구처럼 보이지만 MCP 응답이 아니다"
                            f"({_auth_hdr_desc(r0)}·JSON-RPC 본문 아님"
                            f"{', ' + ctype if ctype else ''}). CDN·방화벽의 차단 페이지일 수 있어 "
                            "서버가 살아 있는지 확인하지 못했다")}
        return {**base, "ok": False}
    t = _jsonrpc(sess["endpoint"], {"jsonrpc": "2.0", "id": 2, "method": "tools/list",
                                    "params": {}},
                 session=sess["session_id"], protocol=sess["protocol"])
    base.update({"http": t.get("status"), "ms": t.get("ms"),
                 "raw": t.get("raw") or "", "session": sess,
                 "body_truncated": t.get("body_truncated")})
    if t.get("status") in (401, 403):
        if mcp_auth_wall(t):
            return {**base, "ok": True, "needs_key": True, "tool_count": None,
                    "why": "핸드셰이크는 됐지만 도구 목록에 키가 필요하다"}
        # initialize가 된 것만으로 살아있음은 확인됐다. 다만 tools/list의 403이 MCP 인증 벽이
        # 아니면(앞단 차단 페이지 등) '키가 필요하다'고 단정하지 않는다(predeploy codex).
        return {**base, "ok": True, "needs_key": False, "tool_count": None,
                "why": (f"initialize는 됐는데 tools/list가 MCP 응답이 아닌 HTTP {t.get('status')}"
                        f"({_auth_hdr_desc(t)}·JSON-RPC 본문 없음)를 받았다 — 도구 수·키 필요 여부 미확인")}
    tools = _tools_from(t.get("raw") or "") if t.get("status") == 200 else None
    if tools is None:
        # **핸드셰이크가 됐다는 것만으로 이미 살아있음이 확인됐다.** 도구 목록을 못 얻은 것은
        # 별개의 미확인이고, 서버 사망의 근거가 아니다.
        why = ("응답이 상한을 넘어 잘렸다 — 도구 수 미확인(측정기 한계, 서버 문제 아님)"
               if t.get("body_truncated") else
               f"initialize는 됐는데 tools/list를 못 읽었다(HTTP {t.get('status')})")
        return {**base, "ok": True, "needs_key": False, "tool_count": None, "why": why}
    return {**base, "ok": True, "needs_key": False, "tool_count": len(tools),
            "tools": tools, "why": "" if tools else "도구 0개 — 껍데기"}


def _sse_open(url: str) -> tuple:
    """구 HTTP+SSE 전송: GET으로 스트림을 열고 `endpoint` 이벤트를 받는다.

    `(열린 스트림, 메시지 보낼 주소, 원응답)`. 규격상 이 전송의 서버는 **POST를 405로
    거절하는 것이 정상**이다 — 종전 두드리개는 그 405를 사망으로 적었다.
    """
    t0 = time.monotonic()
    req = urllib.request.Request(url, method="GET", headers={
        "Accept": "text/event-stream", "Cache-Control": "no-store", "User-Agent": UA})
    try:
        r = urllib.request.urlopen(req, timeout=SSE_TIMEOUT)
    except urllib.error.HTTPError as e:
        return None, None, {"status": e.code, "ms": int((time.monotonic() - t0) * 1000),
                            "raw": e.read().decode("utf-8", "replace")[:800]}
    except (urllib.error.URLError, socket.timeout, OSError) as e:
        return None, None, {"status": None, "ms": int((time.monotonic() - t0) * 1000),
                            "error": f"{type(e).__name__}: {e}"[:160]}
    ms = int((time.monotonic() - t0) * 1000)
    if "text/event-stream" not in (r.headers.get("Content-Type") or ""):
        r.close()
        return None, None, {"status": r.status, "ms": ms, "raw": "",
                            "why": "GET은 200인데 SSE 스트림이 아니다"}
    # **벽시간 상한**(codex 사후 재검증 T-2026W42-10). 소켓 타임아웃은 recv 하나 사이의
    # 침묵만 잰다 — heartbeat가 SSE_TIMEOUT보다 자주 오면 64KiB가 찰 때까지 붙잡혔다.
    # 루프 마감만으로는 개행 없이 바이트를 흘리는 서버의 readline()을 못 끊으므로(교차검증
    # 2차 지적) 마감 시각에 소켓을 shutdown하는 감시 타이머를 같이 건다 — 막힌 recv가 깨어난다.
    deadline = time.monotonic() + SSE_TIMEOUT
    guard = threading.Timer(SSE_TIMEOUT, _sse_hard_stop, (r,))
    guard.daemon = True
    guard.start()
    try:
        return _sse_read_endpoint(r, url, ms, deadline)
    finally:
        guard.cancel()


def _sse_hard_stop(resp) -> None:
    """막힌 readline을 깨운다 — 밑단 소켓을 shutdown(close만으론 recv가 안 깬다)."""
    try:
        resp.fp.raw._sock.shutdown(socket.SHUT_RDWR)
    except Exception:  # noqa: BLE001, S110 — 이미 닫혔거나 구조가 다르면 할 일이 없다
        pass


def _sse_read_endpoint(r, url: str, ms: int, deadline: float) -> tuple:
    ev, data, read, buf = None, [], 0, b""
    while read < SSE_READ_MAX and time.monotonic() < deadline:
        try:
            # 한 번 읽기에 상한 — 개행이 안 와도 4KiB마다 마감을 다시 본다
            piece = r.readline(4096)
        except (OSError, ValueError, AttributeError):
            break
        if not piece:
            break
        read += len(piece)
        # 4KiB 조각은 줄이 아니다 — 개행이 올 때까지 이어 붙인다. 조각을 줄로 읽으면 4KiB를
        # 넘는 endpoint 주소가 잘려 정상 서버의 핸드셰이크가 실패한다(교차검증 3차 지적,
        # T-2026W42-10). 줄 전체도 SSE_READ_MAX(누적 상한) 안에서만 모은다.
        buf += piece
        if not piece.endswith(b"\n"):
            continue
        line, buf = buf, b""
        s = line.decode("utf-8", "replace").rstrip("\r\n")
        if s.startswith("event:"):
            ev = s[6:].strip()
        elif s.startswith("data:"):
            data.append(s[5:].strip())
        elif not s:
            if ev == "endpoint" and data:
                return r, urllib.parse.urljoin(url, data[0]), {"status": 200, "ms": ms}
            ev, data = None, []
    r.close()
    return None, None, {"status": 200, "ms": ms, "raw": "",
                        "why": "SSE는 열렸지만 endpoint 이벤트가 오지 않았다"}


def _sse_wait(stream, want_id: int) -> dict | None:
    """열린 SSE 스트림에서 `id`가 맞는 JSON-RPC 응답을 기다린다."""
    deadline = time.monotonic() + SSE_TIMEOUT
    data, read = [], 0
    while time.monotonic() < deadline and read < SSE_READ_MAX:
        try:
            line = stream.readline()
        except OSError:
            break
        if not line:
            break
        read += len(line)
        s = line.decode("utf-8", "replace").rstrip("\r\n")
        if s.startswith("data:"):
            data.append(s[5:].strip())
        elif not s and data:
            try:
                m = json.loads("".join(data))
            except (ValueError, TypeError):
                m = None
            data = []
            if isinstance(m, dict) and m.get("id") == want_id:
                return m
    return None


def _probe_legacy_sse(url: str) -> dict:
    """구 HTTP+SSE 전송으로 두드린다. 응답은 POST 본문이 아니라 GET 스트림으로 온다."""
    stream, endpoint, r = _sse_open(url)
    base = {"transport": "sse", "http": r.get("status"), "ms": r.get("ms"),
            "raw": r.get("raw") or "", "error": r.get("error"), "url": url}
    if endpoint is None:
        return {**base, "ok": False, "why": r.get("why") or ""}
    try:
        _jsonrpc(endpoint, {"jsonrpc": "2.0", "id": 1, "method": "initialize",
                            "params": {"protocolVersion": PROTOCOL_VERSION,
                                       "capabilities": {},
                                       "clientInfo": {"name": CLIENT_NAME,
                                                      "version": CLIENT_VERSION}}})
        init = _sse_wait(stream, 1)
        if init is None:
            return {**base, "ok": False,
                    "why": "SSE endpoint는 받았는데 initialize 응답이 오지 않았다"}
        _jsonrpc(endpoint, {"jsonrpc": "2.0", "method": "notifications/initialized"})
        _jsonrpc(endpoint, {"jsonrpc": "2.0", "id": 2, "method": "tools/list",
                            "params": {}})
        msg = _sse_wait(stream, 2)
        tools = ((msg or {}).get("result") or {}).get("tools")
        res = (init or {}).get("result") if isinstance(init, dict) else None
        res = res if isinstance(res, dict) else {}
        if not isinstance(res.get("serverInfo"), dict):   # 규격 이탈 serverInfo에 measure_remote가 죽지 않게
            res = {**res, "serverInfo": {}}
        if not isinstance(tools, list):
            # 도구 목록을 못 읽어도 initialize 자기소개는 넘긴다 — 운영 종료 안내 판정이
            # 이 갈래에서 사라지면 종료를 공지한 주소가 살아있음으로 게시된다(predeploy codex).
            return {**base, "ok": True, "needs_key": False, "tool_count": None,
                    "why": "구 SSE 전송으로 핸드셰이크는 됐는데 tools/list를 못 읽었다",
                    "session": {"server_info": res.get("serverInfo") or {},
                                "instructions": res.get("instructions")
                                if isinstance(res.get("instructions"), str) else ""}}
        return {**base, "ok": True, "needs_key": False, "tool_count": len(tools),
                "tools": tools, "why": "" if tools else "도구 0개 — 껍데기",
                # 종료 안내 판정이 구 SSE에서도 서도록 initialize 자기소개를 넘긴다.
                "session": {"server_info": res.get("serverInfo") or {},
                            "instructions": res.get("instructions")
                            if isinstance(res.get("instructions"), str) else "",
                            "protocol": res.get("protocolVersion")}}
    finally:
        try:
            stream.close()
        except OSError:
            pass


# **운영 종료 안내는 살아있음이 아니다** (2026-12-01, 인박스 P1).
#
# 실측: `korean-law-mcp.fly.dev/mcp`는 2026-11-17 운영을 마쳤는데도 `initialize`·`tools/list`에
# 규격대로 200을 준다 — serverInfo.title이 "Korean Law MCP (주소 이전 안내)", version이
# "moved-2026.11.17", instructions 첫 줄이 "[주소 이전 안내] … 운영을 마쳐 법령을 조회하지
# 않습니다", 도구 10개의 설명 앞머리가 전부 "[주소 이전: … 로 바꿔야 동작]"이다. 우리
# 두드리개는 도구 목록이 읽히면 살아있음으로 쳐서 이 주소를 「살아있음 확인·도구 10종」으로
# 게시했다. 도구가 응답은 하지만 **실행되지 않는다고 서버 스스로 말한다.**
#
# 판정은 서버의 자기 선언(serverInfo·instructions 머리)에만 건다 — 도구 설명 본문은 법령
# 서버라면 "폐지·이전" 같은 낱말을 업무 어휘로 쓰므로 보지 않는다(오탐 방지). 머리 300자로
# 자르는 것도 같은 이유다: 종료 안내는 맨 앞에 오고, 업무 설명 깊숙이 나오는 "서비스 종료"는
# 안내가 아니다. **못 잡는 것(정직하게)**: 안내를 HTML 본문으로만 주고 initialize를 아예
# 실패시키는 경우는 이 그물이 아니라 기존 '확인 못 함' 경로로 간다.
# 강한 신호만 쓴다(predeploy codex 2026-12-01): '서비스 종료 이력을 조회한다' 같은 업무 문구나
# 미래 종료 예고는 종료가 아니다. 그래서 **완료형 문구**(운영을 마쳤다·retired·no longer)나
# serverInfo 자기표지(title의 '이전 안내'·version 'moved-…')만 보고, 날짜가 오늘 이후면 버린다.
RETIRE_SIGNS = re.compile(
    r"운영을\s*(?:마(?:쳤|쳐|침)|종료(?:했|하였|됐|되었))|운영이\s*종료(?:됐|되었)|"
    r"주소가\s*(?:바뀌었|이전되었|변경되었)|"
    r"\b(?:this\s+)?endpoint\s+(?:was\s+|has\s+been\s+)(?:retired|moved|decommissioned)\b|"
    r"\bno\s+longer\s+(?:looks\s+up|serves|available|operat)|^\s*\[moved\]", re.I | re.M)
TITLE_SIGNS = re.compile(r"주소\s*이전\s*안내|운영\s*종료\s*안내|\b(?:moved|retired)\b", re.I)
_URL = re.compile(r"https?://[^\s<>\"'`)\]]+")
_DATE = re.compile(r"(20\d\d)\s*[.\-/]\s*(\d{1,2})\s*[.\-/]\s*(\d{1,2})")
_GH_REPO = re.compile(r"github\.com/([\w.-]+/[\w.-]+)", re.I)
# 이전 주소를 가리키는 문맥 — "주소를 X 로 바꾸세요", "X 에서 그대로 동작", "moved to X".
# '문의는 X에서 받는다'를 잡지 않도록 일반 조사 '에서'는 안 받는다 — '에서 그대로 동작'만 받는다.
_MOVED_CTX = re.compile(r"(?:moved\s+to|주소를|새\s*주소는|이전:)\s*`?(https?://\S+?)`?(?=[\s)`'\"]|$)|"
                        r"(https?://\S+?)`?\s*(?:로|으로)\s*(?:바꾸|변경|옮|이전)|"
                        r"(https?://\S+?)`?\s*에서\s*그대로\s*동작", re.I)


def _strip_query(u: str) -> str:
    """공개 경로로 넘기는 주소에서 쿼리·조각을 뗀다 — 서명값·키(`?oc=본인키`)가 실릴 수 있다."""
    try:
        sp = urllib.parse.urlsplit(u.rstrip(".,;:"))
        # 사용자 정보(`user:pass@`)도 뗀다 — 호스트·포트만 남긴다.
        netloc = sp.netloc.rsplit("@", 1)[-1]   # IPv6 대괄호·포트는 그대로 둔다
        return urllib.parse.urlunsplit((sp.scheme, netloc, sp.path, "", ""))
    except ValueError:
        return ""


# 예고형까지 포함한 종료·이전 어휘 — 날짜를 **이 문장에 붙은 것만** 읽기 위한 연결용(판정용 아님).
_END_WORDS = re.compile(r"운영\s*(?:을|이)?\s*(?:마(?:치|쳤|쳐|침|칩)|종료)|서비스\s*(?:를|가)?\s*종료|"
                        r"주소\s*(?:가|를)?\s*(?:이전|변경|바뀌)|\b(?:retir(?:e[sd]?|ing)|moved|decommission(?:ed|ing)?|shut(?:s|ting)?\s*down|"
                        r"sunset|no\s+longer)|\bwill\s+(?:be\s+)?move\b|\bmoving\s+to\b", re.I)


def _sentence_bounds(text: str) -> list[int]:
    """문장 경계 위치(다음 문장 시작) 목록(정렬) — 줄바꿈·'다.'·문장부호+공백.

    숫자 뒤의 점은 보통 경계가 아니다('2026. 11. 17. 운영을' — 한국식 날짜 중간·끝). 다만 온전한
    날짜를 끝맺는 점은 경계다: 하이픈·빗금 날짜('2026-11-17.') 뒤, 또는 점 날짜('2025. 1. 2.')
    뒤에 영문 대문자로 새 문장이 시작될 때.
    """
    out = [i + 1 for i, ch in enumerate(text) if ch == "\n"]
    out += [x.end() for x in re.finditer(r"다\.", text)]
    for x in re.finditer(r"[.!?]\s+", text):
        head = text[max(0, x.start() - 16):x.start()]
        if re.search(r"\d\s*$", head):
            dashed = re.search(r"\d{4}[-/]\d{1,2}[-/]\d{1,2}$", head)
            dotted = (re.search(r"\d{4}\.\s*\d{1,2}\.\s*\d{1,2}$", head)
                      and re.match(r"[A-Z]", text[x.end():x.end() + 1]))
            if not (dashed or dotted):
                continue
        out.append(x.end())
    return sorted(set(out))


def _sentence_date(text: str, pat: re.Pattern, bounds: list[int] | None = None):
    """`pat`이 걸린 문장들을 앞에서부터 보며 그 문장 안의 첫 날짜 매치를 돌려준다(없으면 None).

    같은 문장의 매치는 한 번만 본다 — 원격 안내문이 표현을 반복해도 선형으로 끝난다.
    """
    if bounds is None:
        bounds = _sentence_bounds(text)
    seen = set()
    for sig in pat.finditer(text):
        i = bisect.bisect_right(bounds, sig.start())
        if i in seen:
            continue
        seen.add(i)
        st = bounds[i - 1] if i else 0
        j = bisect.bisect_right(bounds, sig.end())
        en = bounds[j] if j < len(bounds) else len(text)
        m = _DATE.search(text, st, en)
        if m:
            return m
    return None


def retirement_notice(url: str, server_info: dict | None, instructions: str | None,
                      today: str | None = None) -> dict | None:
    """서버가 **스스로** 이 주소의 운영 종료·이전을 알렸으면 그 내용을, 아니면 None.

    반환: `{"on": "YYYY-MM-DD"|None, "moved_to": URL|None, "operator_repo": "owner/repo"|None,
    "evidence": 원문 앞 200자(URL 쿼리 제거)}`. 값은 **원문에 적힌 것만** 뽑는다(없으면 None).
    operator_repo는 안내에 GitHub 저장소가 **하나만** 있을 때만 채운다 — 여럿이면 어느 것이
    운영 저장소인지 원문이 말하지 않는다.
    """
    si = server_info or {}
    title_ver = f"{si.get('title') or ''} {si.get('version') or ''}"
    instr = (instructions or "").strip()
    if not (RETIRE_SIGNS.search(instr[:300]) or TITLE_SIGNS.search(title_ver)
            or re.match(r"^(?:moved|retired)\b", str(si.get("version") or ""), re.I)):
        return None
    full = f"{title_ver} {instr}"
    # 종료일 우선순위(predeploy codex debt afc8a96c measure.py:644):
    # ① serverInfo **자기표지에 붙은 날짜** — title이 '이전/종료 안내'면 title의 날짜, version이
    #    'moved-…'/'retired-…'면 version의 날짜. 본문에 '다음 점검일' 같은 다른 날짜가 먼저 나와도
    #    표지 날짜를 이긴다. 표지가 없는 버전 문자열('2026.12.01')의 날짜는 종료일이 아니다.
    # ② 완료형 종료 문구가 있는 **문장**의 날짜.
    # ③ 완료형이 없으면 **종료·이전을 말하는 문장**(예고형 포함)의 날짜 — 본문 첫 날짜(출시일 등)를
    #    종료일로 읽지 않는다. 그런 문장에 날짜가 없으면 종료일 미상(None)으로 둔다.
    title = str(si.get("title") or "")
    version = str(si.get("version") or "")
    m = None
    # version 자기표지('retired-2026-11-17')의 날짜가 제목 날짜보다 먼저다 — 제목 토막에 괄호로 든
    # 출시일('MCP (2099-01-01 출시) 운영 종료 안내')을 종료일로 읽지 않는다(predeploy codex 61b14096 :723).
    # 단 version이 표지로 **시작할 때만**('2026-11-17 (retired notice)'처럼 날짜가 표지 앞이면 출시일일
    # 수 있으니 제목 다음으로 미룬다).
    vprefix = re.match(r"^(?:moved|retired)\b", version, re.I)
    if vprefix:
        m = _DATE.search(version)
    # 제목은 표지가 든 **토막**('·|,;'·' - '로 나눈 것 — 괄호는 같은 토막)의 날짜만 —
    # '2025-01-02 출시 · 운영 종료 안내'의 출시일을 종료일로 읽지 않고, '운영 종료 안내 (2099-01-01)'의
    # 예고일은 읽는다.
    for seg in ([] if m else re.split(r"[·|,;]|\s[-–—]\s", title)):
        if TITLE_SIGNS.search(seg):
            m = _DATE.search(seg)
            if m:
                break
    if not m and not vprefix and TITLE_SIGNS.search(version):
        m = _DATE.search(version)
    if not m:
        # 완료형 문장의 날짜가 먼저, 없으면 종료·이전 문장(예고형 포함)의 날짜 — '[Moved]' 머리표만
        # 있고 날짜는 다음 줄 예고문에 있는 경우를 읽는다. _END_WORDS는 'move tool' 같은 업무 낱말을
        # 받지 않으므로 날짜 없는 선언 뒤의 업무 문장 날짜로 종료를 무르지 않는다.
        # 단, 머리표가 아닌 **완료형 문장**('This endpoint has been retired.')이 있으면 그 문장에 날짜가
        # 없어도 예고형 문장으로 넘어가지 않는다 — 다른 주소의 '… will move on 2099-01-01'이 이 주소의
        # 종료 선언을 무르지 않게(predeploy codex 61b14096 :735).
        b = _sentence_bounds(instr)
        m = _sentence_date(instr, RETIRE_SIGNS, b)
        # 다른 주소를 주어로 한 완료형('The legacy endpoint has been retired.')은 이 주소의 선언이 아니다 —
        # 'endpoint' 앞에 'this·the·our' 아닌 영어 낱말이 붙으면 빼고 본다(predeploy codex 4·5회차 :747·:753).
        def _self_decl(x):
            if re.fullmatch(r"\s*\[moved\]", x.group(0), re.I):
                return False
            if re.match(r"endpoint\b", x.group(0), re.I):
                prev = re.search(r"([A-Za-z]+)[ \t]+$", instr[max(0, x.start() - 40):x.start()])
                return not prev or prev.group(1).lower() in ("this", "the", "our")
            return True
        if not m and not any(_self_decl(x) for x in RETIRE_SIGNS.finditer(instr)):
            m = _sentence_date(instr, _END_WORDS, b)
    on = None
    if m:
        try:
            on = _date(int(m.group(1)), int(m.group(2)), int(m.group(3))).isoformat()
        except ValueError:
            on = None
    if on and on > (today or measured_today()):
        return None                       # 예고는 종료가 아니다 — 그날 다시 잰다
    here = _strip_query(url).rstrip("/")
    def ok(u):
        u2 = _strip_query(u)
        h = (urllib.parse.urlsplit(u2).hostname or "").lower() if u2 else ""
        return u2 if h and u2.rstrip("/") != here and not h.endswith("github.com") else None
    moved_to = None
    for mm in _MOVED_CTX.finditer(full):
        moved_to = ok(mm.group(1) or mm.group(2) or mm.group(3))
        if moved_to:
            break
    # 운영 저장소는 **서버가 자기 이름으로 부르는** 저장소일 때만 단정한다 — 안내의 GitHub 링크가
    # 하나이고 그 저장소 이름이 serverInfo.name을 담을 때. 참고 링크 하나로 남의 것이라 적지 않는다.
    repos = {g.rstrip(".").lower(): g.rstrip(".") for g in _GH_REPO.findall(full)}
    sname = re.sub(r"[^a-z0-9]", "", str(si.get("name") or "").lower())
    op = next(iter(repos.values())) if len(repos) == 1 else None
    base = re.sub(r"[^a-z0-9]", "", op.split("/")[-1].lower()) if op else ""
    if op and not (sname and base in (sname, sname + "mcp", "mcp" + sname)):
        op = None
    # 원문 발췌는 싣지 않는다 — 본문에 키가 적혀 있을 수 있고(predeploy codex), 날짜·주소는 위에서 뽑았다.
    return {"on": on, "moved_to": moved_to, "operator_repo": op}


def retired_why(note: dict, listed: bool = True) -> str:
    """운영 종료 안내를 사람이 읽는 한 줄로. 원문에 없는 값은 쓰지 않는다."""
    # 현행 주소를 앞에 둔다 — 명단 표의 증상 칸은 앞 80자만 싣는다.
    s = "운영자가 이 주소의 운영 종료를 알렸다" + (f"({note['on']})" if note.get("on") else "")
    if note.get("moved_to"):
        s += f" — 현행 주소 {note['moved_to']}"
    return s + (". 도구 목록은 오지만 호출은 실행되지 않는다고 서버 스스로 밝힌다" if listed else
                ". 호출은 실행되지 않는다고 서버 스스로 밝힌다")


def attribute_retired(rec: dict) -> None:
    """종료 안내가 **다른 저장소**를 가리키면 그 주소는 이 항목의 서버가 아니다 — 같은 줄에 밝힌다.

    실측 2026-12-01: googyosoo/korean-law-portal(교사용 웹 포털)의 README가 남의 서버 주소
    `korean-law-mcp.fly.dev`를 연결법으로 안내했고, 우리는 그 주소를 이 포털의 엔드포인트로
    게시했다. 그 주소의 종료 안내는 github.com/chrisryugj/korean-law-mcp를 가리킨다 — 운영자가
    다르다. 주소를 지우지 않고(우리가 두드린 사실은 사실이다) 누구의 주소인지를 적는다.
    """
    rm = rec.get("remote") or {}
    note = rm.get("retired") or {}
    op = (note.get("operator_repo") or "").lower()
    mine = (rec.get("repo_url") or "").lower().rstrip("/")
    if not op or not mine or mine.endswith("/" + op):
        return
    note["not_this_repo"] = True
    rm["why"] = ((rm.get("why") or "") + f". 이 주소는 이 저장소의 서버가 아니다 — 응답의 종료 "
                 f"안내가 {note['operator_repo']}를 가리킨다(이 저장소 README가 그 주소를 안내했다)")


# ── 호스트별 줄(lane) — 같은 호스트는 한 번에 하나, 다른 호스트는 동시에 ────────────────
# 2026-12-21. 측정은 순차였고 12-20 회차 1,142건이 46분이었다(모집단은 주당 170~310건씩 는다).
# 종전 간격은 **남의 서버에 지우는 부하**를 줄이려는 예의다(README). 그 예의의 단위는 서버이지
# 우리 측정 전체가 아니다 — 서로 다른 서버를 동시에 재는 것은 어느 서버의 부하도 늘리지 않는다.
# 그래서 줄을 호스트로 나눈다: 한 줄 안은 종전과 똑같이 한 건씩(간격 포함), 줄끼리만 병렬이다.
_GATES: dict = {}
_GATES_LOCK = threading.Lock()


def _host_gate(host: str) -> threading.Lock:
    """그 호스트에 대한 호출을 한 번에 하나로 묶는 자물쇠(줄 밖에서 같은 호스트를 칠 때의 그물)."""
    with _GATES_LOCK:
        return _GATES.setdefault((host or "").lower(), threading.Lock())


def host_of(url: str) -> str:
    try:
        return (urllib.parse.urlsplit(url).hostname or "").lower() or url
    except ValueError:
        return url


def host_aliases(prev_items: list | None) -> dict:
    """지난 측정에서 **리다이렉트로 이어진 호스트들**을 한 줄로 묶는 지도 `{호스트: 대표}`.

    주소 A가 B로 옮겨 갔으면 A를 재는 일은 곧 B를 치는 일이다 — A·B를 다른 줄에 두면 B가
    동시에 두 번 맞을 수 있다. 대표는 묶음 안 사전순 최소(결정적). **못 잡는 것(정직하게)**:
    이번 회차에 처음 생긴 리다이렉트, 이름은 다르지만 같은 기계(공유 IP·CDN)인 호스트.
    """
    parent: dict = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for r in prev_items or []:
        rm = (r or {}).get("remote") or {}
        if rm.get("redirected_from") and rm.get("url"):
            a, b = find(host_of(rm["redirected_from"])), find(host_of(rm["url"]))
            if a != b:
                parent[max(a, b)] = min(a, b)
    return {h: find(h) for h in list(parent)}


def run_lanes(tasks: list, workers: int = WORKERS, on_done=None) -> list:
    """`tasks` = [(줄 이름 | None, 인자 없는 함수)]. 결과를 **입력 순서대로** 돌려준다.

    - 같은 줄의 일은 입력 순서대로 한 번에 하나 — 겹치지 않는다(간격은 일 안의 sleep이 둔다).
    - 줄 이름이 None이면 네트워크를 안 치는 일이라 혼자 한 줄이다.
    - `workers<=1`이면 줄을 짓지 않고 입력 순서 그대로 돈다(종전 순차와 같은 호출 순서).
    - 한 일이 예외를 내면 남은 일을 시작하지 않고 그 예외를 그대로 올린다(종전 순차와 같다 —
      GitHub 401을 삼키지 않는다).
    """
    results: list = [None] * len(tasks)
    done = [0]
    lock = threading.Lock()

    def _tick():
        with lock:
            done[0] += 1
            n = done[0]
        if on_done:
            on_done(n, len(tasks))

    if workers <= 1:
        for i, (_k, fn) in enumerate(tasks):
            results[i] = fn()
            _tick()
        return results
    lanes: dict = {}
    for i, (k, fn) in enumerate(tasks):
        lanes.setdefault(("solo", i) if k is None else ("host", k), []).append((i, fn))
    # 긴 줄부터 — 가장 긴 줄(apick.app 309건)이 벽시계의 바닥이라 늦게 시작하면 그만큼 늘어난다.
    order = sorted(lanes, key=lambda k: -len(lanes[k]))
    stop = threading.Event()

    def _lane(key):
        for i, fn in lanes[key]:
            if stop.is_set():
                return
            try:
                results[i] = fn()
            except BaseException:
                stop.set()
                raise
            _tick()

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers,
                                               thread_name_prefix="lane") as ex:
        futs = [ex.submit(_lane, k) for k in order]
        err = None
        for f in futs:
            try:
                f.result()
            except BaseException as e:  # noqa: BLE001 — 첫 예외를 그대로 올린다
                err = err or e
    if err is not None:
        raise err
    return results


def measure_remote(url: str) -> dict:
    """한 서버를 두드려 **세 갈래 판정**을 낸다 — 살아있음 확인 / 확인 못 함 / 죽음 확인.

    한 번만 재면 콜드 스타트를 재게 된다. 실측 2026-08-18:
    `gateway.pipeworx.io/dart-kr`가 1회 측정에서 2,057ms였는데 연달아 부르니 57ms였다(36배).
    서버리스(Workers·Render)는 첫 호출이 기동 시간을 포함하므로 1회 값으로 순위를 매기면
    **느린 서버가 아니라 안 쓰이는 서버**를 벌주게 된다. 그래서 둘 다 싣는다.

    **1회 실패로 남의 서버를 죽었다고 공표하지 않는다**(2026-08-18 mydart: 15초 타임아웃
    무응답 판정 직후 재시도에서 208ms). 여기에 2026-09-03 하나를 더한다 — **전송 방식이
    안 맞아 못 본 것도 남의 사망이 아니다.** 4xx는 다른 전송으로 한 번 더 물어보고,
    그래도 못 보면 '죽음'이 아니라 '확인 못 함'으로 적는다(T-2026W35-119).
    """
    tried = []
    r = _probe_streamable(url)
    tried.append("streamable-http")
    retried = False
    # 연결 실패·5xx는 일시 장애일 수 있다 — 같은 전송으로 한 번 더.
    if not r["ok"] and (r.get("http") is None or (r.get("http") or 0) >= 500):
        time.sleep(3)
        retried = True
        r2 = _probe_streamable(url)
        if r2["ok"] or r2.get("http") is not None:
            r = r2
    # **4xx는 전송이 틀렸다는 신호다.** 구 HTTP+SSE 전송으로 한 번 더 물어본다.
    if not r["ok"] and r.get("http") in TRANSPORT_MISMATCH:
        time.sleep(0.5)
        s = _probe_legacy_sse(url)
        tried.append("sse")
        if s["ok"]:
            r = s
        else:
            r = {**r, "sse_why": s.get("why") or s.get("error") or f"HTTP {s.get('http')}"}

    out = {"url": r.get("url") or url, "http": r.get("http"),
           "cold_ms": r.get("ms"), "latency_ms": r.get("ms"),
           "retried": retried, "transports_tried": tried,
           "transport": r["transport"] if r["ok"] else None}
    if r.get("redirected_from"):
        out["redirected_from"] = r["redirected_from"]
    sess = r.get("session") or {}
    if sess.get("protocol"):
        out["protocol_version"] = sess["protocol"]
    if (sess.get("server_info") or {}).get("name"):
        out["server_name"] = sess["server_info"]["name"]

    if not r["ok"]:
        why = (r.get("why") or "").strip()
        if r.get("error"):
            evid = _down_evidence(r["error"])
            status = DOWN if evid else UNVERIFIED
            why = why or r["error"]
            note = evid or "우리 호출로는 확인이 안 됐다 — 죽었다는 뜻이 아니다"
        else:
            status = UNVERIFIED
            why = why or f"HTTP {r.get('http')}"
            note = ("전송 방식이 안 맞았을 수 있다 — 규격을 지키는 서버도 이 코드를 준다"
                    if r.get("http") in TRANSPORT_MISMATCH else
                    "우리 호출로는 확인이 안 됐다 — 죽었다는 뜻이 아니다")
        return {**out, "status": status, "status_label": STATUS_LABEL[status],
                "reachable": False, "why": why, "status_note": note,
                **({"sse_why": r["sse_why"]} if r.get("sse_why") else {}),
                **({"error_body": r["raw"][:400]} if r.get("raw") else {})}

    # 운영 종료 안내 — 응답은 왔지만 서버가 스스로 '여기선 실행 안 한다'고 했다. 살아있음이
    # 아니다. 도구 수·품질은 안내용 껍데기라 싣지 않는다(10종이 실행 가능한 것처럼 읽힌다).
    retired = retirement_notice(out["url"], sess.get("server_info"), sess.get("instructions"))
    if retired:
        return {**out, "transport": out["transport"], "status": DOWN,
                "status_label": STATUS_LABEL[DOWN], "reachable": False,
                "tool_count": None, "retired": retired,
                "why": retired_why(retired, listed=r.get("tool_count") is not None),
                "status_note": ("운영자 자신의 운영 종료 공지가 근거다 — 우리 호출 실패가 아니다"
                                + (f". 같은 서버의 현행 주소는 {retired['moved_to']}"
                                   if retired.get("moved_to") else ""))}

    # 살아있음 확인 — 웜은 같은 세션으로 이어 부른다(핸드셰이크를 매번 새로 하지 않는다).
    if r.get("tool_count") is not None and sess.get("endpoint"):
        warm = []
        for _ in range(2):
            time.sleep(0.4)
            w = _jsonrpc(sess["endpoint"],
                         {"jsonrpc": "2.0", "id": 3, "method": "tools/list", "params": {}},
                         session=sess.get("session_id"), protocol=sess.get("protocol"))
            if w.get("status") == 200:
                warm.append(w["ms"])
        if warm:
            out["warm_ms"] = min(warm)
            out["latency_ms"] = min(warm)

    live = {**out, "status": LIVE, "status_label": STATUS_LABEL[LIVE], "reachable": True,
            "needs_key": bool(r.get("needs_key")), "tool_count": r.get("tool_count"),
            "why": r.get("why") or ""}
    tools = r.get("tools")
    if isinstance(tools, list):
        live["quality"] = _tool_quality(tools)
        live["specs"] = tool_specs(tools)
        # **도구 이름은 measured.json에 남긴다**(2026-12-20, tool_drift.py). 스키마 전문은
        # schemas/(gitignore)로 빠지므로 이 이름이 없으면 git 이력에 개수만 남아, 채점 뒤
        # 무엇이 빠졌는지(io.boim/vendors 입찰 도구 종료) 다음 렌더가 이름으로 말하지 못한다.
        live["tool_names"] = sorted({t["name"] for t in tools
                                     if isinstance(t, dict) and isinstance(t.get("name"), str)})
    return live


# **주소의 출처가 판정의 강도를 정한다** (2026-08-19, T-2026W34-107).
#
# 레지스트리 주소는 **관리자가 직접 등록한 것**이다 — 응답이 없으면 "등록한 주소가 죽었다"고
# 말할 자격이 있다. 그러나 README에서 정규식으로 뽑은 주소는 **우리 추정**이고, 응답이 없을 때
# 그것은 "이 서버가 죽었다"가 아니라 **"우리가 이 서버의 주소를 못 찾았다"**이다. 둘을 한 표에
# 실으면 남의 제품에 근거 없는 사망 선고를 하게 된다(기치 ②: 못 봄 != 없음, 기치 ③: 남의 것도 알린다).
#
# 실측 2026-08-19 — 양방향으로 틀렸다. README 추정 41건 중 12건이 그 서버의 주소가 아니었다:
#   거짓 사망 8건  glama.ai/mcp(2·우리 contract-compass 포함) · lobehub.com/mcp(2) ·
#                  home-assistant.io · huggingface.co/spaces/MCP · smithery.ai 목록페이지 ·
#                  xxxx.ngrok.io(README의 placeholder를 그대로 두드렸다)
#   거짓 생존 4건  narajangteo-* 4건이 antigravity.google/docs/mcp(구글 문서 페이지)의 HTTP 200을
#                  근거로 "응답하는 서버" 표에 실렸다. 문서 페이지는 무엇이든 200을 준다.
#
# 그물을 두 겹 친다. 하나는 썩고 하나는 안 썩는다 — 그래서 둘 다 둔다.
#   (1) 알려진 디렉터리·문서 호스트 명단. 정확하지만 새 사이트가 생기면 뒤처진다(썩는다).
#       `server.smithery.ai/@user/x/mcp`는 실제 호스팅 엔드포인트라 통과시킨다 — 막는 것은
#       `smithery.ai/servers/...` 목록 페이지 쪽이다.
#   (2) **같은 README 추정 주소가 서로 다른 프로젝트 2곳 이상에 나오면 그건 남의 주소다.**
#       명단 없이 스스로 갱신되는 규칙이라 새 디렉터리 사이트도 잡는다. 단 tools/list가 실제로
#       읽힌 주소는 예외로 남긴다 — 포크·중복 프로젝트가 진짜 엔드포인트를 공유하는 경우가 있고
#       (korean-law-mcp.fly.dev, service.datahub.kr) 그때는 증거가 명단을 이긴다.
#   명단엔 **제3자 공식 원격 MCP 호스트**도 든다(playmcp.kakao.com 2026-11-15, mcp.notion.com
#   2026-11-19). 로컬 서버 README가 "노션도 연결하세요"로 적은 주소가 OAuth 벽(401)이라
#   protocol_confirmed를 통과했고, 그 프로젝트가 노션의 401로 '살아있음'이 됐다. (2)는 그
#   주소를 적은 README가 한 곳뿐이면 못 잡는다.
THIRD_PARTY = re.compile(
    r"^https://(?:www\.)?(?:glama\.ai|lobehub\.com|smithery\.ai|mcp\.so|pulsemcp\.com|"
    r"mcpservers\.org|antigravity\.google|home-assistant\.io|huggingface\.co|"
    r"cursor\.com|claude\.ai|openai\.com|playmcp\.kakao\.com|mcp\.notion\.com|docs\.[\w.-]+)/", re.I)
# 패키지 레지스트리 페이지는 서버가 아니라 배포판 안내다(2026-10-11, codex F1 —
# `pypi.org/project/mcp-…`가 `/mcp`로 잘려 `unverified`로 /down에 실렸다).
PKG_REGISTRY = re.compile(r"^https://(?:www\.)?(?:pypi\.org|(?:registry\.)?npmjs\.(?:com|org))/",
                          re.I)
# README가 "여기에 당신 주소를 넣으세요"로 남겨 둔 자리. 실제로 xxxx.ngrok.io를 두드렸다.
# **자리표시자는 우리말로도 쓴다(2026-09-14).** `내도메인.vercel.app`이 영어 명단만 보는 이
# 그물을 그대로 통과해 두드림까지 갔다. 한국어 README를 모으는 목록이 영어 자리표시자만
# 아는 것은 구멍이 아니라 기본값이었다 — 같은 자리에 우리말을 같이 적는다.
# **IDE 설치 배지는 서버가 아니라 클라이언트로 가는 문이다(2026-10-31).** README 첫머리의
# "VS Code에 설치" 배지 `insiders.vscode.dev/redirect/mcp/install?config=…`가 추출기에서
# `/redirect/mcp`로 잘려 엔드포인트로 골라졌고, 그 주소는 VS Code 웹 화면(HTML 200)을 줘서
# chrisryugj/korean-law-mcp(살아 있는 서버)가 「확인 못 함」으로 게시될 뻔했다. 진짜 주소는
# 배지의 config 안에 인코딩돼 있다. 판정은 이름 명단이 아니라 성격으로 — 호스트가 IDE이고
# 경로가 설치 리다이렉트(`/redirect`·`install-mcp`)이거나, 아예 IDE 딥링크 스킴(`vscode:`·
# `cursor:` 등)이면 출처를 가리지 않고 주소가 아니다.
INSTALL_LINK = re.compile(
    r"^(?:(?:vscode|vscode-insiders|cursor|windsurf|zed|lmstudio):|"
    r"https?://(?:[\w-]+\.)*(?:vscode\.dev|visualstudio\.com|cursor\.(?:com|sh)|"
    r"windsurf\.com|codeium\.com|lmstudio\.ai)/(?:[\w-]+/)*?(?:redirect|install-mcp)(?![\w-]))",
    re.I)
PLACEHOLDER = re.compile(
    r"//(?:xxx+|yyy+|your|my|host|domain|내도메인|내서버|도메인|당신|예시)[\w-]*\.", re.I)


def not_an_endpoint(url: str) -> str:
    """출처와 무관하게 **서버 주소일 수 없는** 것이면 사유를, 아니면 빈 문자열.

    third_party_addr의 명단·자리표시자 판정은 README 추정분에만 건다(레지스트리 자기신고
    `mydart.eocpa.kr`가 `my…` 자리표시자 규칙에 걸린다). 이 둘은 구조로 판정되므로 출처를
    가리지 않는다 — 게시 이력에서 이어받은 주소(carryover, confidence 없음)도 여기를 지난다
    (2026-10-11 predeploy codex: 이어받기 경로가 README 그물을 우회했다).
    """
    if PKG_REGISTRY.search(url):
        return "패키지 레지스트리 페이지 주소(서버가 아니라 배포판 안내)"
    if INSTALL_LINK.search(url):
        return "IDE 설치 리다이렉트·딥링크(서버가 아니라 클라이언트 설치 배지)"
    # `https://.../mcp` — README의 생략 표기. 빈 라벨·점 하나 없는 호스트는 주소가 아니다
    # (2026-10-11, codex F1: 두드려서 UnicodeError가 났고 그게 `unverified`로 게시됐다).
    try:
        host = urllib.parse.urlsplit(url).hostname or ""
    except ValueError:
        host = ""
    try:
        ipaddress.ip_address(host)        # IP 리터럴(IPv6는 점이 없다)은 주소다
        return ""
    except ValueError:
        pass
    if "." not in host or any(not lab for lab in host.split(".")):
        return "README의 생략 표기(호스트가 주소가 아니다)"
    return ""


def third_party_addr(url: str) -> str:
    """이 주소가 그 서버의 것이 아니라고 볼 근거가 있으면 사유를, 없으면 빈 문자열."""
    if THIRD_PARTY.search(url):
        return "제3자 디렉터리·문서 사이트 주소"
    if PLACEHOLDER.search(url):
        return "README의 placeholder 주소"
    return not_an_endpoint(url)


# **한 README가 /mcp 주소를 여러 개 뱉으면 그건 설치 안내문이다**(codex 교차검증 2026-08-19).
# 실측: narajangteo-* 4건의 README에 "당신의 클라이언트에 추가하기" 블록이 있어 Claude·Cursor·
# VS Code·Zed·Warp 등 **클라이언트 문서 주소 16개**가 전부 엔드포인트 후보로 잡혔다. 첫 주소만
# 막고 다음으로 넘어가면 이번엔 OpenAI 문서를 두드린다 — 명단으로는 끝이 없다.
# 진짜 서버는 자기 주소를 1~2개 적는다. 이 규칙은 명단과 달리 썩지 않는다.
BOILERPLATE_MIN = 4


def protocol_confirmed(rm: dict) -> bool:
    """이 주소가 정말 MCP 서버인지 **관측으로** 확인됐나.

    tools/list가 읽혔거나(도구 수를 셌다) 인증 벽에 막혔다면(401/403) 그 주소는 MCP를 말한다.
    200을 주지만 tools/list를 못 읽는 것은 확인이 아니다 — 문서 페이지가 정확히 그렇게 생겼다.
    """
    return rm.get("tool_count") is not None or bool(rm.get("needs_key"))


def pick_endpoint(remotes: list, shared: dict) -> tuple:
    """이 프로젝트의 주소로 무엇을 두드릴지 고른다. `(고른 것, 못 고른 사유)`.

    레지스트리 수집분에는 confidence가 없다 = 관리자 자기신고 주소라 그대로 믿는다.
    README 추정분은 세 규칙을 거친다(전부 codex 교차검증 2026-08-19에서 나온 결함):
      1. README가 /mcp 주소를 여러 개 뱉으면 그건 클라이언트 설치 안내문이다 → 전부 버린다.
      2. **막힌 주소에서 멈추지 않는다** — 뒤에 진짜 주소가 있다(contract-compass는
         glama.ai 다음 줄이 contract.sallim.app/mcp였다).
      3. 여러 프로젝트에 같이 적힌 주소는 뒤로 미룬다 — 그런 건 대개 남의 것이다.
    """
    readme = [r for r in remotes if r.get("confidence") == "readme"]
    if len(readme) >= BOILERPLATE_MIN and len(readme) == len(remotes):
        return None, (f"README에 /mcp 주소가 {len(readme)}개 있다 — 자기 주소가 아니라 "
                      "클라이언트 설치 안내문이다")
    def _why(r):
        if r.get("confidence") == "readme":
            return third_party_addr(r["url"])
        # 게시 이력에서 이어받은 주소(carryover)는 출처 표식(confidence)이 없어 README 명단을
        # 우회했다 — 그 주소가 원래 README 추정이었으면 남의 공용 주소(PlayMCP 게이트웨이·
        # 노션 공식 MCP)가 저장소 확인 실패 회차에 되살아나 그 401이 다시 생존으로 게시된다
        # (predeploy codex 2026-11-19). 명단은 걸고 자리표시자 규칙은 걸지 않는다 — 레지스트리
        # 자기신고(`mydart.eocpa.kr`)도 이어받기로 들어온다.
        if r.get("carried") and THIRD_PARTY.search(r["url"]):
            return "제3자 디렉터리·문서 사이트 주소"
        return not_an_endpoint(r["url"])
    usable = [r for r in remotes if not _why(r)]
    usable.sort(key=lambda r: shared.get(r["url"], 0) if r.get("confidence") == "readme" else 0)
    if usable:
        return usable[0], ""
    if remotes:
        return None, f"{_why(remotes[0])}({remotes[0]['url']})"
    return None, ""


class _HealthOnlyRedirect(urllib.request.HTTPRedirectHandler):
    """`/health` 조회는 **`/health`로 가는 리다이렉트만** 따라간다(2026-12-21).

    다른 경로로 보내는 리다이렉트는 공시가 아니다 — 실측 apick.app은 `/mcp/<서버>/health`에
    302 `Location: /error`를 주고, 종전 코드는 그 오류 HTML(6KB)을 한 번 더 받아 JSON 파싱에
    실패한 뒤 `disclosed: False`로 적었다. 판정은 같고 요청만 서버당 1건 더 나갔다(그 호스트
    309곳 = 309건). 따라가지 않으면 HTTPError로 올라와 같은 `disclosed: False`가 된다.
    `/health`로 끝나는 곳(경로 정규화·호스트 이전)은 종전대로 따라간다.
    """

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        path = urllib.parse.urlsplit(newurl).path.rstrip("/")
        if not path.endswith("/health"):
            return None
        return super().redirect_request(req, fp, code, msg, headers, newurl)


_HEALTH_OPENER = urllib.request.build_opener(_HealthOnlyRedirect)


def measure_paid_disclosure(mcp_url: str) -> dict:
    """유료 게이트를 **서버가 스스로 밝히는가**.

    왜 이 축이 필요한가(2026-08-18 사장님 지적): `tools/list`는 유료 도구도 그냥 보여준다.
    그래서 "무인증 · 47종"이라고만 적으면 **47종을 공짜로 다 쓴다**는 뜻으로 읽힌다 —
    우리 서버가 실은 무료 37 / 유료 10인데도 그랬다. 우리 자신을 부풀리는 표기였다.

    **밖에서는 판정할 수 없다.** 유료인지 알려면 실제로 불러서 거절당해야 하는데 그건
    남의 서버에 부담이고 오판 위험이다. 그래서 재는 것은 유료 여부가 아니라
    **공시 여부**다 — 밝히는 서버가 모델에게 정직한 서버다. 못 읽으면 `None`이고,
    `None`은 "무료"가 아니라 "확인 못 했다"는 뜻이다(표에도 그렇게 쓴다).
    """
    base = mcp_url.split("?")[0].rstrip("/")
    try:
        req = urllib.request.Request(base + "/health", headers={"User-Agent": UA})
        with _HEALTH_OPENER.open(req, timeout=10) as r:
            d = json.load(r)
    except Exception:
        return {"disclosed": False}
    t = d.get("tools")
    if isinstance(t, dict) and "free" in t:
        return {"disclosed": True, "total": t.get("total"),
                "free": t.get("free"), "paid": t.get("paid")}
    return {"disclosed": False}


# enrich 쪽 파서가 새면 여기서 잡는다(2026-08-20, T-2026W34-107). **레지스트리 404는 두 가지
# 뜻이 될 수 있다** — 그 패키지가 없거나, 우리가 엉뚱한 것을 물어봤거나. 종전 코드는 둘을 구분하지
# 않고 전부 `설치 불가`로 확정해, `pip install -r requirements.txt`의 `-r`을 물어보고는 남의 서버
# 15건을 공개 measured.json에 '설치 불가'로 박았다. 이름이 이름다워 보이지 않으면 **묻지 않는다** —
# 답을 모르는 것과 없는 것을 갈라 적는 것이 우리가 파는 물건이다.
def _implausible(ident: str) -> str | None:
    """패키지명으로 볼 수 없는 식별자면 그 이유를, 이름다우면 None."""
    if ident.startswith("-"):
        return f"설치 명령의 옵션(`{ident}`)이 패키지명으로 잡혔다 — 이름을 못 읽었다"
    if "://" in ident or ident.startswith("git+"):
        return "패키지명이 아니라 주소다 — 이름을 못 읽었다"
    if ident.endswith((".txt", ".py", ".js", ".ts", ".json", ".toml")):
        return f"패키지명이 아니라 파일명(`{ident}`)이다 — 이름을 못 읽었다"
    if not re.fullmatch(r"@?[\w.-]+(?:/[\w.-]+)?", ident):
        return "패키지명 형식이 아니다 — 이름을 못 읽었다"
    if any(ident == b or ident.startswith(b + "/") for b in NOT_A_SERVER_PKG):
        # 있는 패키지이긴 하다 — 남의 것이다. `installable: true`로 적으면 저장소만 있는
        # 서버가 '배포됨'으로 올라간다(실측: @smithery/cli·@anthropic-ai/mcpb·tsx).
        return f"`{ident}`는 설치기·런너 패키지라 이 서버의 배포판이 아니다 — 배포 여부를 못 쟀다"
    return None


def measure_package(p: dict) -> dict:
    kind, ident = (p.get("type") or "").lower(), p.get("id") or ""
    if not ident:
        return {"type": kind, "installable": None, "why": "식별자 없음"}
    why = _implausible(ident)
    if why:
        # `installable: None` = 못 쟀다. False로 적으면 남의 서버를 우리 파서 결함으로 깎는다.
        return {"type": kind, "id": ident, "installable": None, "why": why}
    url = (f"https://registry.npmjs.org/{urllib.parse.quote(ident, safe='@')}" if kind == "npm"
           else f"https://pypi.org/pypi/{ident}/json" if kind in ("pypi", "python") else None)
    if not url:
        return {"type": kind, "id": ident, "installable": None, "why": f"조회 경로 없음({kind})"}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        # 레지스트리 하나엔 한 번에 하나 — 줄이 다른 일(--repair-packages의 README 재추출 줄)이
        # 같은 레지스트리를 칠 때도 겹치지 않게 자물쇠로 한 번 더 묶는다.
        with _host_gate(host_of(url)), urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            d = json.load(r)
        # 설치형(stdio) 서버는 원격 호출로 잴 수 없다. 대신 **배포가 실제로 있고 언제인지**가
        # 그 서버의 '지금 되냐'다 — 패키지가 없으면 README가 뭐라 하든 설치가 안 된다.
        last = ""
        if kind == "npm":
            last = ((d.get("time") or {}).get("modified") or "")[:10]
            ver = (d.get("dist-tags") or {}).get("latest", "")
        else:
            last = (((d.get("urls") or [{}])[0]).get("upload_time") or "")[:10]
            ver = (d.get("info") or {}).get("version", "")
        return {"type": kind, "id": ident, "installable": True,
                "last_publish": last or None, "version": ver or None}
    except urllib.error.HTTPError as e:
        return {"type": kind, "id": ident, "installable": e.code != 404,
                "why": "레지스트리에 없다(설치 불가)" if e.code == 404 else f"HTTP {e.code}"}
    except Exception as e:
        return {"type": kind, "id": ident, "installable": None, "why": f"미확인 {type(e).__name__}"}


def repair_packages(workers: int = WORKERS) -> int:
    """이미 나간 measured.json의 패키지 축만 다시 잰다 (2026-08-20, T-2026W34-107).

    **남의 MCP 서버는 두드리지 않는다** — README와 npm/PyPI 레지스트리만 본다. 파서를 고쳤을 때
    전체 재측정(원격 55곳 재프로브)을 하지 않고도 이미 게시된 거짓 판정을 회수할 수 있어야 한다.
    이름을 못 읽은 항목은 README를 다시 읽어 고친 파서로 재추출하고, 그래도 못 고르면
    `installable: null`로 **못 쟀다고 적는다**(false로 적으면 남의 서버를 우리 결함으로 깎는다).

    실행: python3 measure.py --repair-packages
    """
    import enrich
    d = json.load(open("measured.json", encoding="utf-8"))
    token = enrich.github_token()
    def _one(r):
        pkg = r.get("package")
        before = dict(pkg)
        ident, kind = pkg["id"], pkg.get("type") or ""
        why = _implausible(ident)
        if why:
            # README를 고친 파서로 다시 읽는다. 그래도 이름을 못 고르면 **이름을 싣지 않는다** —
            # `id: "-r"`을 남기면 남의 서버에 대해 우리가 읽지도 못한 이름을 게시하는 셈이다.
            repo = (r.get("repo_url") or "").removeprefix("https://github.com/")
            rm = enrich._readme(repo, token) if repo else None
            fresh = None
            if rm:
                for rx, k in ((enrich.RE_NPX, "npm"), (enrich.RE_UVX, "pypi"),
                              (enrich.RE_PIP, "pypi")):
                    cand = next((x for x in (enrich._pkg_from_cmd(m.group(1))
                                             for m in rx.finditer(rm)) if x), None)
                    if cand and enrich.owns_pkg(repo, cand):
                        fresh, kind = cand, k
                        break
            after = (measure_package({"type": kind, "id": fresh}) if fresh else
                     {"type": kind, "installable": None, "why": why, "unreadable_id": ident})
        else:
            # 읽히는 이름이어도 **누구의 것인지**는 별개다. README의 `pip install playwright`·
            # `pip install fastmcp`를 그 서버의 배포판으로 계상하고 있었다(실측 8건: docxtpl·
            # huggingface_hub·playwright·mcp·workspace·fastmcp×2·method). 오탐 8건과 오폄하
            # 1건 중 우리는 후자를 고른다 — '못 쟀다'는 정직하고 '배포됨'은 거짓이다.
            repo = (r.get("repo_url") or "").removeprefix("https://github.com/")
            if repo and not enrich.owns_pkg(repo, ident):
                after = {"type": kind, "installable": None,
                         "why": f"`{ident}`가 이 저장소의 배포판인지 확인하지 못했다 — "
                                "README 설치 명령이 의존성 안내일 수 있다",
                         "unattributed_id": ident}
            else:
                after = measure_package({"type": kind, "id": ident})
        # `self_hostable`은 건드리지 않는다 — 그 값은 '설치 명령이 있었다'는 뜻이고 그건 여전히
        # 사실이다(패키지명을 못 읽은 것과 소스 설치가 안 되는 것은 다른 얘기다).
        time.sleep(0.2)
        return before, after

    # 줄은 이 레코드가 칠 외부 호스트로 — 이름을 못 읽은 것은 GitHub(README 재추출)부터 친다.
    # GitHub은 공식 안내가 '한 사용자의 요청은 직렬로'라 한 줄이다. 레지스트리 호출은
    # measure_package의 자물쇠가 줄을 가로질러서도 한 번에 하나로 묶는다.
    todo = [r for r in d["items"] if (r.get("package") or {}).get("id")]
    tasks = [("api.github.com" if _implausible(r["package"]["id"])
              else REGISTRY_HOSTS.get((r["package"].get("type") or "").lower()),
              (lambda r=r: _one(r))) for r in todo]
    changed = []
    for r, (before, after) in zip(todo, run_lanes(tasks, workers)):
        if after != before:
            r["package"] = after
            changed.append((r["name"], before, after))
    # 원격 서버를 안 두드린 런이므로 `measured_at`(응답 측정일)은 **건드리지 않는다** —
    # 여기서 같이 밀면 패키지 파서만 고치고도 "응답을 오늘 쟀다"고 게시하게 된다.
    d["repackaged_at"] = measured_today()
    json.dump(d, open("measured.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"패키지 축 재측정 — 바뀐 항목 {len(changed)}건")
    for name, b, a2 in changed:
        print(f"  {name}\n    전: id={b.get('id')!r} installable={b.get('installable')!r} {b.get('why','')}"
              f"\n    후: id={a2.get('id')!r} installable={a2.get('installable')!r} {a2.get('why','')}")
    return 0


def measure_license(repo_url: str, token: str | None) -> dict:
    """저장소가 실제로 **오픈소스인가** — GitHub이 인정한 라이선스(SPDX)로만 판정한다.

    `저장소 주소가 있다`를 오픈소스로 계상하지 않는다. 비공개·삭제(404)와 라이선스 없음
    (= 기본값 All rights reserved)은 서로 다른 사실이고, 둘 다 "오픈소스"가 아니다.
    """
    repo = (repo_url or "").removeprefix("https://github.com/").strip("/")
    if not repo or repo.count("/") != 1:
        return {"license": None, "repo": None, "why": "GitHub 저장소 주소가 없어 못 쟀다"}
    if not token:
        return {"license": None, "repo": repo, "why": "토큰 없이 조회하지 않았다"}
    d = enrich._api(f"/repos/{repo}", token)
    err = d.get("_err") if isinstance(d, dict) else "bad"
    if err:
        # 404는 **비공개이거나 지워졌다**는 뜻이다. "오픈소스 아님"으로 단정하지 않는다.
        return {"license": None, "repo": repo, "public": None,
                "why": f"저장소를 못 읽었다({err}) — 비공개·삭제·이름 변경 중 하나"}
    spdx = ((d.get("license") or {}).get("spdx_id") or "").strip()
    if spdx in ("", "NOASSERTION"):
        spdx = None
    return {"license": spdx, "repo": repo, "public": not d.get("private", False),
            "why": "" if spdx else "저장소는 공개지만 라이선스 파일이 없다 — 기본값은 저작권 전부 유보다"}


def self_hosting_state(rec: dict) -> tuple[str, str]:
    """셀프호스팅 축 — **이름과 뜻이 어긋나지 않게** 3상태로 적는다.

    2026-08-21(T-2026W34-110) 교정. 종전 `self_hostable = bool(packages) or None`은 실제로는
    "레지스트리에 배포 패키지가 선언돼 있나"였는데 이름은 셀프호스팅이라 읽혔다. 그 정의로는
    **소스가 공개된 서버가 셀프호스팅 불가로 게시된다** — 우리 서버 둘이 정확히 그 자리였고,
    교정 결과 우리 위치는 좋아지지 않고 나빠졌다(아래 `source_only`의 단서를 함께 싣기 때문).
    """
    pkg = rec.get("package") or {}
    if pkg.get("installable") is True:
        return "packaged", "배포판을 설치해 자기 것으로 띄울 수 있다"
    oss = rec.get("open_source") or {}
    if oss.get("license"):
        return "source_only", f"배포판은 없고 소스만 공개({oss['license']}) — 띄우려면 직접 빌드해야 한다"
    if oss.get("public"):
        return "source_only", "배포판은 없고 소스만 공개(라이선스 없음) — 법적으로 재사용이 열려 있지 않다"
    return "unknown", "배포판도 공개 소스도 확인하지 못했다 — 불가가 아니라 미확인이다"


def measure_axes() -> int:
    """우리가 지는 항목(D-2026W34-22 ②)을 실제로 재서 measured.json에 넣는다.

    원격 서버를 두드리지 않는 런이므로 `measured_at`은 건드리지 않는다 —
    같이 밀면 "응답을 오늘 쟀다"고 게시하게 된다(패키지 축에서 배운 것).
    """
    token = enrich.github_token()
    d = json.load(open("measured.json", encoding="utf-8"))
    seen: dict[str, dict] = {}
    for i, r in enumerate(d["items"], 1):
        url = r.get("repo_url") or ""
        if url not in seen:
            seen[url] = measure_license(url, token)
            time.sleep(0.1)
        r["open_source"] = dict(seen[url])
        state, why = self_hosting_state(r)
        r["self_hosting"] = {"state": state, "why": why}
        # 옛 필드는 남긴다 — 지우면 이 값을 읽던 남의 재계산이 조용히 깨진다.
        # 다만 뜻이 달랐다는 것을 값 옆에 박아 둔다.
        r["self_hostable_note"] = "옛 축(=배포 패키지 선언 여부). 뜻이 이름과 달라 self_hosting으로 교체했다"
        if i % 25 == 0:
            print(f"  … {i}/{len(d['items'])}")
    d["axes_at"] = measured_today()
    json.dump(d, open("measured.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    lic = collections.Counter(r["open_source"].get("license") or "없음/못읽음" for r in d["items"])
    st = collections.Counter(r["self_hosting"]["state"] for r in d["items"])
    print(f"\n불리 축 측정 {len(d['items'])}건 (저장소 {len(seen)}개 조회)")
    print("  셀프호스팅:", dict(st))
    print("  라이선스 상위:", dict(lic.most_common(6)))
    return 0


def limit_verdict(population_n: int, limit: int, allow_truncate: bool = False) -> tuple[bool, str]:
    """측정 상한이 모집단을 자르는지 판정한다 — (진행해도 되나, 한 줄 설명).

    **상한은 모집단에서 파생한다 — 숫자로 박지 않는다**(2026-12-21). 2026-12-20 회차가
    프롬프트의 `--limit 900`으로 모집단 1142건을 잘라 지난주 살아있던 서버 73건을 게시에서
    지웠고(measured.json은 처음부터 다시 쓰인다), 상한을 1500으로 올려 전수를 다시 재느라
    회차가 3시간 상한에 걸려 죽었다. 모집단은 한 주에 832→1142로 는다 — 어떤 숫자를 박아도
    언젠가 다시 자른다. 그래서 기본은 상한 없음(전수)이고, 모집단보다 작은 상한은 경고가
    아니라 **거부**다. 디버그로 일부만 재려면 `--allow-truncate`를 명시해야 한다.
    """
    if not limit or limit >= population_n:
        lim = "상한 없음" if not limit else f"상한 {limit}"
        return True, f"상한 판정: 통과 — 모집단 {population_n}건 전수 측정({lim})"
    cut = population_n - limit
    if allow_truncate:
        return True, (f"상한 판정: 경고 — --limit {limit}이 모집단 {population_n}건 중 {cut}건을 "
                      "자른다(--allow-truncate). 이 measured.json은 부분본이다 — 게시하지 마라")
    return False, (f"상한 판정: 거부(rc=2) — --limit {limit}이 모집단 {population_n}건 중 {cut}건을 "
                   "자른다. 잘린 서버는 measured.json에서 통째로 빠져 게시에서 사라진다. "
                   "정규 회차는 --limit 없이 돌려라(디버그면 --allow-truncate)")


def _remote_part(url: str, url_src: str, repo_url: str) -> dict:
    """한 서버를 잰다 — 원격 판정 + (살아 있으면) 유료 공시 + 다음 호출 전 간격.

    전부 **같은 호스트**를 치므로 한 줄 안의 한 일이다. PAUSE도 여기서 둔다 — 같은 호스트의
    다음 서버는 이 간격 뒤에야 시작한다(종전 순차 루프의 간격과 같은 자리).
    """
    rm = measure_remote(url)
    rm["url_source"] = url_src
    part = {"remote": rm}
    attribute_retired({"remote": rm, "repo_url": repo_url})
    if rm.get("reachable"):
        part["paid_disclosure"] = measure_paid_disclosure(url)
    time.sleep(PAUSE)
    return part


def measure_population(items: list, workers: int = WORKERS, prev_items: list | None = None,
                       progress: bool = True) -> tuple[list, list]:
    """모집단을 재서 `(레코드, 경계 노트)`를 낸다. **결과는 입력 순서대로** — 줄을 어떻게
    돌았든 같은 입력이면 같은 구조다(종전 순차 루프의 키 순서·노트 순서를 그대로 지킨다).

    줄: 원격은 엔드포인트 호스트(지난 측정의 리다이렉트로 이어진 호스트는 한 줄), 패키지는
    레지스트리 호스트(npm·PyPI 각각 한 줄). 네트워크를 안 치는 일은 줄이 없다.
    """
    # 측정 **전에** 센다 — 여러 프로젝트에 같이 적힌 주소를 뒤로 미루려면 미리 알아야 한다.
    shared_readme = collections.Counter(
        r["url"] for it in items for r in (it.get("remotes") or [])
        if r.get("url") and r.get("confidence") == "readme")
    alias = host_aliases(prev_items)

    tasks, plan = [], []
    for it in items:
        remotes = [r for r in (it.get("remotes") or []) if r.get("url")]
        pick, why = pick_endpoint(remotes, shared_readme)
        ri = pi = None
        if pick:
            url_src = pick.get("confidence") or "registry"
            h = host_of(pick["url"])
            ri = len(tasks)
            tasks.append((alias.get(h, h),
                          (lambda u=pick["url"], s=url_src, ru=it.get("repo_url", ""):
                           _remote_part(u, s, ru))))
        pkgs = it.get("packages") or []
        if pkgs:
            pi = len(tasks)
            tasks.append((REGISTRY_HOSTS.get((pkgs[0].get("type") or "").lower()),
                          (lambda p=pkgs[0]: measure_package(p))))
        plan.append((it, why, ri, pi, bool(pkgs)))

    def _prog(n, total):
        if progress and (n % 20 == 0 or n == total):
            print(f"  … {n}/{total} (호출 단위)", flush=True)

    res = run_lanes(tasks, workers, on_done=_prog)

    out, notes, noted = [], [], set()
    for it, why, ri, pi, has_pkg in plan:
        rec = {"name": it["name"], "repo_url": it.get("repo_url", ""),
               "stars": it.get("stars"), "pushed": it.get("pushed"),
               "archived": it.get("archived"), "sources": it["sources"]}
        rec["remote"] = None
        if why:
            # 두드리지도 않는다 — 남의 문서 사이트에 POST를 날릴 이유가 없다.
            notes.append(f"{it['name']}: {why}라 **측정 대상에서 뺐다** — 이 서버가 "
                         "안 된다는 뜻이 아니라 우리가 이 서버의 주소를 모른다는 뜻이다")
            noted.add(it["name"])
        if ri is not None:
            part = res[ri]
            rec["remote"] = part["remote"]
            if "paid_disclosure" in part:
                rec["paid_disclosure"] = part["paid_disclosure"]
        rec["package"] = res[pi] if pi is not None else None
        # 우리가 지는 항목 — 원격 전용은 셀프호스팅 불가
        rec["self_hostable"] = has_pkg or None
        if rec["remote"] is None and rec["package"] is None and it["name"] not in noted:
            notes.append(f"{it['name']}: 원격 주소도 배포 패키지도 없어 **가동 여부를 못 쟀다**(레지스트리 미등록)")
        out.append(rec)

    # **2차 그물 — 명단 없이 스스로 갱신되는 쪽**(위 THIRD_PARTY 주석 (2)).
    # 같은 README 추정 주소가 서로 다른 프로젝트에 2번 이상 나오면 그건 누구의 것도 아닌
    # 디렉터리·문서 주소다. 단 tools/list가 실제로 읽힌 주소는 남긴다(포크가 진짜 엔드포인트를
    # 공유하는 경우 — 증거가 명단을 이긴다).
    shared = shared_readme
    for r in out:
        rm = r.get("remote") or {}
        if (rm.get("url_source") == "readme" and shared[rm.get("url")] > 1
                and not protocol_confirmed(rm)):
            notes.append(f"{r['name']}: README 추정 주소 {rm['url']}가 다른 프로젝트 "
                         f"{shared[rm['url']] - 1}곳에도 같이 적혀 있고 MCP 응답도 없다 — "
                         "그 서버의 주소가 아니라고 보고 **측정 대상에서 뺐다**")
            r["remote"] = None
            r.pop("paid_disclosure", None)
    return out, notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0,
                    help="수동 디버그용 상한. 0(기본)=모집단 전수. 모집단보다 작으면 "
                         "--allow-truncate 없이는 거부한다(rc=2)")
    ap.add_argument("--allow-truncate", action="store_true",
                    help="모집단을 자르는 --limit을 허용(디버그 전용 — measured.json이 부분본이 된다)")
    ap.add_argument("--dry-run", action="store_true",
                    help="모집단·상한 판정만 출력하고 원격 호출·파일 쓰기 없이 끝낸다")
    ap.add_argument("--bucket", default="keep")
    ap.add_argument("--workers", type=int, default=WORKERS,
                    help=f"서로 다른 호스트를 동시에 몇 곳까지 재나(기본 {WORKERS}). 같은 호스트는 "
                         "늘 한 번에 하나다. 1이면 종전 순차와 같은 호출 순서")
    ap.add_argument("--repair-packages", action="store_true",
                    help="measured.json의 패키지 축만 재측정(원격 서버 미접촉)")
    ap.add_argument("--measure-axes", action="store_true",
                    help="우리가 지는 항목(오픈소스·셀프호스팅)만 재측정(원격 서버 미접촉)")
    a = ap.parse_args()
    # GitHub 401은 enrich._api가 예외로 올린다(토큰 만료를 '못 읽음'으로 삼키면 전 항목이
    # 0/0으로 덮였다 — 2026-11-22). 두 축 재측정도 enrich와 같이 **쓰지 않고 rc=3**으로 멈춘다:
    # 종전엔 예외가 그대로 터져 트레이스백·rc=1이었다(predeploy codex 2026-12-01 지적).
    # 파일 쓰기는 두 함수 모두 루프 뒤 한 번이라, 여기서 멈추면 measured.json은 그대로다.
    if a.repair_packages or a.measure_axes:
        try:
            return repair_packages(a.workers) if a.repair_packages else measure_axes()
        except enrich.GithubAuthError:
            print("GitHub 인증 실패(401) — 토큰 없음·만료·무효. measured.json을 덮어쓰지 않고 중단",
                  file=sys.stderr)
            return 3

    src = json.load(open("candidates_filtered.json", encoding="utf-8"))
    # **모집단은 판정기 둘을 다 읽는다**(2026-09-14, T-2026W38-18). 종전엔 키워드 판정기의
    # `keep`만 쟀다 — 그래서 그 판정기가 `review`로 미룬 것 중 **우리 LLM 분류기가 데이터
    # 제공형이라고 판정한 105건**(KOSIS·DART·특허청·법령, 그리고 우리 `korea-stay`)이
    # 통째로 측정 밖에 있는데 게시본은 그 모집단을 「후보 전체」라고 적었다. 승격 규칙과
    # 그 근거는 `population.py`에 있고, 안 잰 것은 이제 게시본이 명단으로 싣는다.
    # **분류가 없으면 멈춘다**(fail-closed, codex 교차검증 2026-09-14). 경고만 찍고 keep만
    # 재면 이 커밋이 고치러 온 누락이 그대로 재발하는데, measured.json은 **처음부터 다시
    # 쓰이므로** 좁아진 모집단이 조용히 게시본이 된다. 렌더가 축 결손에 걸어 둔 것과 같은
    # 문턱이다 — 모르는 채로 재느니 회차가 멈추는 편이 정직하다.
    try:
        cls = population.load_classification()
    except OSError:
        print("측정 중단 — classification.json이 없다. 승격 없이 keep만 재면 LLM 분류기가 "
              "데이터 제공형이라 한 후보가 통째로 빠진 채 measured.json을 덮어쓴다. "
              "분류 단계를 먼저 돌려라(진단용이면 --bucket review 처럼 통을 지정하라).",
              file=sys.stderr)
        return 1
    items = population.measurable(src["items"], cls, a.bucket)
    prom = len(items) - sum(1 for i in src["items"] if i["verdict"] == a.bucket)
    print(f"측정 모집단 {len(items)}건 = {a.bucket} "
          f"{len(items) - prom}건 + 분류기 승격 {prom}건(review인데 데이터 제공형)")
    ok, verdict = limit_verdict(len(items), a.limit, a.allow_truncate)
    cut = bool(a.limit) and a.limit < len(items)
    print(verdict, file=sys.stderr if cut else sys.stdout)
    if not ok:
        return 2
    if a.dry_run:
        return 0
    if a.limit:
        items = items[:a.limit]

    prev = None
    try:
        prev = json.load(open("measured.json", encoding="utf-8")).get("items")
    except (OSError, ValueError, AttributeError):
        pass   # 첫 회차·깨진 파일 — 리다이렉트 묶음 없이 호스트 이름만으로 줄을 짓는다
    out, notes = measure_population(items, workers=a.workers, prev_items=prev)

    # 스키마는 별도 파일로 — measured.json에 넣으면 원자료가 매주 그만큼 불어난다
    # (candidates 5MB 때 배운 것). 프로브만 읽으므로 분리해도 손해가 없다.
    import os
    os.makedirs("schemas", exist_ok=True)
    specs = {}
    for r in out:
        sp = (r.get("remote") or {}).pop("specs", None)
        if sp:
            specs[r["name"]] = sp
    json.dump({"note": "호출에 필요한 최소 스키마(이름·필수인자·읽기전용·설명 앞 200자). probe_quality.py(호출)와 value_add.py(축③ 판정)가 읽는다.",
               "items": specs}, open("schemas/tools.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)

    json.dump({"measured": len(out), "unmeasurable": len(notes), "boundaries": notes,
               "criteria_note": "항목은 결과를 보기 전에 PROTOCOL.md에 고정됐다. "
                                "사후 변경 금지 — 바꾼 적이 있으면 그 개정 이력도 거기 있다.",
               "measured_at": measured_today(),
               "items": out}, open("measured.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)

    live = [r for r in out if (r.get("remote") or {}).get("reachable")]
    keyed = [r for r in live if (r.get("remote") or {}).get("needs_key")]
    disc = [r for r in live if (r.get("paid_disclosure") or {}).get("disclosed")]
    print(f"\n측정 {len(out)}건 · 원격 응답 {len(live)}건 · 그중 키 필요 {len(keyed)}건")
    print(f"무료/유료를 스스로 공시하는 서버 {len(disc)}건 — 나머지는 '확인 못 함'이지 '무료'가 아니다")
    print(f"측정 불가 {len(notes)}건 (원격 주소도 패키지도 없음 — 0건이 아니라 미확인)")
    print("\n■ 실제로 응답한 서버 (키 없이 되는 것 우선)")
    for r in sorted(live, key=lambda x: (x["remote"].get("needs_key") or False,
                                         -(x["remote"].get("tool_count") or 0)))[:15]:
        rm = r["remote"]
        key = "키필요" if rm.get("needs_key") else "무인증"
        warm = rm.get("warm_ms")
        cold = rm.get("cold_ms")
        gap = f"  (콜드 {cold}ms)" if warm and cold and cold > warm * 3 else ""
        print(f"  {key}  도구{str(rm.get('tool_count') or '?'):>4}개  "
              f"{str(warm or cold):>5}ms{gap:<16}  {r['name'][:38]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
