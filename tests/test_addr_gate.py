#!/usr/bin/env python3
"""주소 판정 그물의 회귀 고정 (2026-08-19, T-2026W34-107).

**이 목록의 유일한 상품은 판정값이다.** 판정이 틀리면 남의 제품에 사망 선고를 하거나
문서 페이지를 살아있는 서버로 싣는다 — 2026-08-19에 양쪽 다 실제로 일어났고(거짓 사망 8건·
거짓 생존 4건) 그걸 고친 것이 이 그물이다. 그래서 그 12건을 그대로 케이스로 박는다.
고치는 것만으로는 다음 회차에 다시 통과한다.

네트워크를 타지 않는다 — 순수 함수만 검사한다.
실행: python3 tests/test_addr_gate.py   (rc=0 통과)
"""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


measure = _load("measure")
enrich = _load("enrich")

# 2026-08-19 실측에서 실제로 잘못 판정된 주소들. 앞의 값이 "빼야 한다".
BLOCK = [
    ("https://glama.ai/mcp", "거짓 사망 2건 — 우리 contract-compass 포함"),
    ("https://lobehub.com/mcp", "거짓 사망 2건"),
    ("https://smithery.ai/servers/greennuri/mcp", "목록 페이지"),
    ("https://antigravity.google/docs/mcp", "거짓 생존 4건 — 구글 문서 페이지가 200을 준다"),
    ("https://www.home-assistant.io/integrations/mcp", "남의 문서"),
    ("https://huggingface.co/spaces/MCP", "남의 문서"),
    ("https://xxxx.ngrok.io/mcp", "README placeholder"),
    # 2026-09-14 회차를 통째로 죽인 주소. 자리표시자를 우리말로 쓴 것뿐인데 영어 명단만 보는
    # 그물을 통과했고, 두드리는 단계에서 urllib이 latin-1 헤더 인코딩에 걸려 예외로 끝났다.
    # 2026-11-15 회차: 카카오 PlayMCP **공용 게이트웨이**. 로그인 벽(401)이라 "MCP가 응답한다"로
    # 읽혀 두 README(naver-search-mcp·smishing-stop-mcp)가 같은 주소로 합쳐지고 살아있음으로
    # 실렸다 — 그 401은 카카오의 것이지 그 서버의 것이 아니다.
    ("https://playmcp.kakao.com/mcp", "공용 게이트웨이 401을 그 서버의 생존으로 읽었다"),
    # 2026-11-19 야간 스윕: 로컬(stdio) 서버의 README가 "노션 연결" 안내로 적은 **노션 공식 원격
    # MCP 주소**. OAuth 벽(401)이라 protocol_confirmed를 통과해 그 프로젝트가 '살아있음 확인'으로
    # 실렸다 — 그 401은 노션의 것이다. 잘 알려진 제3자 공식 원격 MCP 호스트는 명단으로 막는다.
    ("https://mcp.notion.com/mcp", "제3자 공식 원격 MCP의 OAuth 401을 그 프로젝트의 생존으로 읽었다"),
    ("https://내도메인.vercel.app/api/mcp", "한국어 자리표시자 — 404건 중 259번째에서 회차가 죽었다"),
]
# 반대편 — 이건 진짜 엔드포인트라 막으면 안 된다(과잉 차단 회귀 방지).
ALLOW = [
    "https://server.smithery.ai/@isnow890/data4library-mcp/mcp",   # 호스팅 실주소
    "https://korean-law-mcp.fly.dev/mcp",
    "https://service.datahub.kr/projects/public-data-lens/mcp",
    "https://mcp.koreanpulse.dev/mcp",
    "https://academyinfo-mcp-433006350023.asia-northeast3.run.app/mcp",
]


def main() -> int:
    fails = []
    for url, why in BLOCK:
        if not measure.third_party_addr(url):
            fails.append(f"measure가 통과시킴: {url} ({why})")
        if not enrich.SKIP_HOST.search(url):
            fails.append(f"enrich가 통과시킴: {url} ({why})")
    for url in ALLOW:
        if measure.third_party_addr(url):
            fails.append(f"measure가 실주소를 막음: {url}")
        if enrich.SKIP_HOST.search(url):
            fails.append(f"enrich가 실주소를 막음: {url}")

    # --- 주소 고르기 (codex 교차검증 2026-08-19에서 나온 결함 3건) ---
    R = lambda u: {"url": u, "confidence": "readme"}          # noqa: E731
    # 첫 주소가 막혀도 뒤의 진짜 주소를 잡아야 한다 (실측: contract-compass)
    pick, _ = measure.pick_endpoint(
        [R("https://glama.ai/mcp"), R("https://contract.sallim.app/mcp")], {})
    if not pick or pick["url"] != "https://contract.sallim.app/mcp":
        fails.append(f"막힌 첫 주소에서 멈췄다 — 고른 것: {pick}")
    # README가 /mcp를 여러 개 뱉으면 설치 안내문이다 (실측: narajangteo-* 16개)
    boiler = [R(f"https://client{i}.example.dev/docs/mcp") for i in range(16)]
    pick, why = measure.pick_endpoint(boiler, {})
    if pick or "설치 안내문" not in why:
        fails.append(f"설치 안내문 보일러플레이트를 통과시켰다 — {pick} / {why}")
    # 여러 프로젝트가 공유하는 주소보다 그 프로젝트 고유 주소를 먼저 본다
    pick, _ = measure.pick_endpoint(
        [R("https://shared.example.dev/mcp"), R("https://mine.example.dev/mcp")],
        {"https://shared.example.dev/mcp": 4})
    if not pick or pick["url"] != "https://mine.example.dev/mcp":
        fails.append(f"공유 주소를 고유 주소보다 먼저 골랐다 — {pick}")
    # 레지스트리 자기신고 주소는 명단을 타지 않는다
    pick, _ = measure.pick_endpoint([{"url": "https://glama.ai/mcp"}], {})
    if not pick:
        fails.append("레지스트리 자기신고 주소를 버렸다")

    # --- IDE 설치 배지는 엔드포인트가 아니다 (2026-10-31, chrisryugj/korean-law-mcp) ---
    # README의 "VS Code에 설치" 배지가 `/redirect/mcp`로 잘려 골라졌고 HTML 200을 받아
    # 살아 있는 서버가 「확인 못 함」으로 게시될 뻔했다. 출처(readme·자기신고)를 가리지 않는다.
    for url in ("https://insiders.vscode.dev/redirect/mcp",
                "https://vscode.dev/redirect/mcp/install?name=x&config=%7B%7D",
                "https://cursor.com/en/install-mcp?name=x&config=e30%3D",
                "https://cursor.com/install-mcp?name=x",
                "cursor://anysphere.cursor-deeplink/mcp/install?name=x",
                "vscode:mcp/install?%7B%7D"):
        if not measure.not_an_endpoint(url):
            fails.append(f"IDE 설치 링크를 엔드포인트로 통과시켰다: {url}")
        pick, _ = measure.pick_endpoint([{"url": url}], {})
        if pick:
            fails.append(f"자기신고 경로로 IDE 설치 링크를 골랐다: {url}")
    pick, _ = measure.pick_endpoint(
        [R("https://insiders.vscode.dev/redirect/mcp"), R("https://korean-law-mcp.fly.dev/mcp")], {})
    if not pick or pick["url"] != "https://korean-law-mcp.fly.dev/mcp":
        fails.append(f"설치 배지 다음의 실주소를 못 골랐다 — 고른 것: {pick}")
    # 과잉 차단 방지 — 호스트가 IDE가 아니면 경로에 redirect가 있어도 막지 않는다
    for url in ("https://foo.example.com/redirect/mcp", "https://redirect.example.com/mcp"):
        if measure.not_an_endpoint(url):
            fails.append(f"IDE가 아닌 호스트를 설치 링크로 막았다: {url}")

    # --- 규격 이탈 서버 하나가 전체 측정을 죽이면 안 된다 ---
    q = measure._tool_quality([{"name": "a", "description": "x" * 30}, "문자열", None])
    if q.get("malformed") != 2:
        fails.append(f"규격 이탈 도구를 조용히 버렸거나 죽었다 — {q}")
    if measure._tool_quality(["a", "b"]).get("malformed") != 2:
        fails.append("도구가 전부 규격 이탈일 때 공시가 없다")

    # 그물을 지나쳐 두드림까지 가더라도 회차가 죽으면 안 된다(2026-09-14). 이 주소는 헤더
    # 인코딩에서 걸려 네트워크를 타지 않으므로 오프라인에서 그대로 검사할 수 있다.
    r = measure._request("https://내도메인.vercel.app/api/mcp", method="GET")
    if not isinstance(r, dict) or not r.get("error"):
        fails.append(f"비-latin1 주소를 오류 기록으로 받지 못했다 — {r}")

    # 프로토콜 증거 — 200뿐인 것은 확인이 아니다(문서 페이지가 정확히 그렇게 생겼다).
    if not measure.protocol_confirmed({"tool_count": 0}):
        fails.append("도구 0개도 tools/list가 읽힌 것이므로 확인이다")
    if not measure.protocol_confirmed({"tool_count": None, "needs_key": True}):
        fails.append("401/403 인증 벽은 MCP 응답의 증거다")
    if measure.protocol_confirmed({"tool_count": None, "reachable": True}):
        fails.append("200이지만 tools/list를 못 읽은 것을 확인으로 처리했다")

    for f in fails:
        print("FAIL", f)
    print(f"{'실패 ' + str(len(fails)) + '건' if fails else '통과'} — "
          f"차단 {len(BLOCK)} · 허용 {len(ALLOW)} · 주소고르기 4 · 설치배지 9 · 규격이탈 2 · 증거규칙 3 · 전송예외 1")
    return 1 if fails else 0


def test_addr_gate():
    """**이 파일은 2026-09-14까지 스위트에서 한 건도 안 돌았다.**

    `pytest tests/ -q`는 `test_` 함수를 수집하는데 여기엔 `main()`밖에 없어, 207건을
    초록으로 세면서 이 판정기만 통째로 건너뛰고 있었다(`--collect-only` 실측 0건). 남의
    제품에 사망 선고를 할지 정하는 그물이 정작 회귀 밖에 있었던 것이고, 그래서 같은 날
    자리표시자 하나가 회차를 죽일 때까지 아무도 몰랐다. 게이트를 새로 만드는 것이 아니라
    있는 게이트를 실제로 돌게 하는 한 줄이다.
    """
    assert main() == 0


if __name__ == "__main__":
    sys.exit(main())
