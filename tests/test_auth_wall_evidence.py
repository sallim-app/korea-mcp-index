"""401/403이 MCP 서버의 인증 벽일 때만 '살아있음·인증 필요'로 친다 (2026-12-11 감사 F8).

계기: `com.empresskorea/kbeauty-agent-commons`는 Cloudflare WAF의 HTML 'Access Restricted'
403(WWW-Authenticate 없음·JSON-RPC 아님)을 줬는데 measure.py가 본문·헤더를 안 보고
'살아있음 확인·인증 필요'로 게시했다. PROTOCOL의 live = 'MCP 응답을 실제로 받았다'.
나머지 401/403 살아있음 39건은 WWW-Authenticate: Bearer resource_metadata 또는
JSON-RPC -32001 본문이라 그대로 live여야 한다 — 양쪽을 다 고정한다.

바깥을 두드리지 않는다 — 전송은 전부 목이다.
"""
import json
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import measure  # noqa: E402
from test_mcp_probe import http_error, install  # noqa: E402

WAF_HTML = (b"<!DOCTYPE html><html><head><title>Access Restricted</title></head>"
            b"<body><h1>Access Restricted</h1><p>Cloudflare Ray ID: 8f00</p></body></html>")


@pytest.fixture(autouse=True)
def _no_sleep(monkeypatch):
    monkeypatch.setattr(measure.time, "sleep", lambda *_a: None)


def test_waf_html_403_is_unverified_not_live(monkeypatch):
    install(monkeypatch, lambda c: (_ for _ in ()).throw(
        http_error(c["url"], 403, {"Content-Type": "text/html; charset=UTF-8"}, WAF_HTML)))
    out = measure.measure_remote("https://empresskorea.example/kb-agent-network/mcp")
    assert out["status"] == measure.UNVERIFIED, out
    assert out["reachable"] is False
    assert not out.get("needs_key")
    assert "MCP 응답이 아니다" in out["why"] and "text/html" in out["why"]


def test_bearer_resource_metadata_401_stays_live(monkeypatch):
    hdr = {"WWW-Authenticate": 'Bearer resource_metadata="https://x.example/.well-known/'
                               'oauth-protected-resource"', "Content-Type": "application/json"}
    install(monkeypatch, lambda c: (_ for _ in ()).throw(
        http_error(c["url"], 401, hdr, b'{"error":"invalid_token"}')))
    out = measure.measure_remote("https://x.example/mcp")
    assert out["status"] == measure.LIVE, out
    assert out["needs_key"] is True


def test_jsonrpc_32001_403_stays_live(monkeypatch):
    body = json.dumps({"jsonrpc": "2.0", "id": 1,
                       "error": {"code": -32001, "message": "Unauthorized"}}).encode()
    install(monkeypatch, lambda c: (_ for _ in ()).throw(
        http_error(c["url"], 403, {"Content-Type": "application/json"}, body)))
    out = measure.measure_remote("https://y.example/mcp")
    assert out["status"] == measure.LIVE, out
    assert out["needs_key"] is True


def test_protocol_logs_the_verdict_change():
    p = (pathlib.Path(__file__).resolve().parent.parent / "PROTOCOL.md").read_text(encoding="utf-8")
    rows = [ln for ln in p.split("## 개정 이력", 1)[1].splitlines() if ln.startswith("| 2026-12-11 |")]
    assert any("WWW-Authenticate" in r and "2026-12-13" in r for r in rows)


# ── predeploy codex 2026-12-11 지적분 ───────────────────────────────────────
def test_plain_api_json_error_is_not_an_mcp_wall():
    """일반 HTTP API의 `{"error":{"code":401}}`는 JSON-RPC가 아니다."""
    r = {"status": 401, "headers": {"content-type": "application/json"},
         "raw": '{"error":{"code":401,"message":"unauthorized"}}'}
    assert measure.mcp_auth_wall(r) is False
    r2 = {**r, "raw": '{"error":{"code":-32001,"message":"Unauthorized"}}'}
    assert measure.mcp_auth_wall(r2) is True


def test_tools_list_html_403_after_handshake_is_not_needs_key(monkeypatch):
    from test_mcp_probe import FakeResponse, rpc_ok, INIT_RESULT

    def handler(c):
        m = (c["body"] or {}).get("method") if isinstance(c["body"], dict) else None
        if m == "initialize":
            return rpc_ok(1, INIT_RESULT)
        if m == "notifications/initialized":
            return FakeResponse(202, b"")
        raise http_error(c["url"], 403, {"Content-Type": "text/html"}, WAF_HTML)

    install(monkeypatch, handler)
    out = measure.measure_remote("https://z.example/mcp")
    assert out["status"] == measure.LIVE        # initialize가 됐으니 살아있음은 확인됐다
    assert out["needs_key"] is False and out["tool_count"] is None
    assert "MCP 응답이 아닌" in out["why"]


def test_legacy_sse_keeps_server_info_when_tools_list_fails(monkeypatch):
    info = {"name": "korean-law", "title": "Korean Law MCP (주소 이전 안내)", "version": "moved-1"}
    import io
    monkeypatch.setattr(measure, "_sse_open", lambda u: (io.BytesIO(), u + "/msg", {"status": 200}))
    monkeypatch.setattr(measure, "_jsonrpc", lambda *a, **k: {"status": 202})
    waits = iter([{"result": {"serverInfo": info, "instructions": "운영을 마쳤습니다."}}, None])
    monkeypatch.setattr(measure, "_sse_wait", lambda s, i: next(waits))
    r = measure._probe_legacy_sse("https://old.example/sse")
    assert r["ok"] is True and r["tool_count"] is None
    assert r["session"]["server_info"] == info


def test_title_only_notice_with_future_date_in_body_is_not_retired():
    assert measure.retirement_notice(
        "https://x.example/mcp", {"name": "x", "title": "운영 종료 안내", "version": "1"},
        "이 서버는 2099-01-01에 운영을 종료합니다.", today="2026-12-11") is None


# ── predeploy codex 2차 ─────────────────────────────────────────────────────
def test_basic_challenge_and_non_reserved_codes_are_not_walls():
    html = {"status": 403, "headers": {"www-authenticate": 'Basic realm="proxy"',
                                       "content-type": "text/html"}, "raw": "<html></html>"}
    assert measure.mcp_auth_wall(html) is False
    assert measure.mcp_auth_wall({"headers": {}, "raw": '{"error":{"code":-1}}'}) is False
    assert measure.mcp_auth_wall({"headers": {"www-authenticate": 'Bearer resource_metadata="x"'},
                                  "raw": ""}) is True


def test_legacy_sse_non_dict_server_info_does_not_crash(monkeypatch):
    import io
    monkeypatch.setattr(measure, "_sse_open", lambda u: (io.BytesIO(), u + "/msg", {"status": 200}))
    monkeypatch.setattr(measure, "_jsonrpc", lambda *a, **k: {"status": 202})
    waits = iter([{"result": {"serverInfo": "weird", "instructions": ""}}, None])
    monkeypatch.setattr(measure, "_sse_wait", lambda s, i: next(waits))
    r = measure._probe_legacy_sse("https://old.example/sse")
    assert r["session"]["server_info"] == {}


def test_version_date_does_not_override_future_body_date():
    assert measure.retirement_notice(
        "https://x.example/mcp", {"name": "x", "title": "운영 종료 안내", "version": "2026.12.01"},
        "이 서버는 2099-01-01에 운영을 종료합니다.", today="2026-12-11") is None


def test_retired_why_without_tool_list_does_not_claim_list():
    assert "도구 목록은 오지만" not in measure.retired_why({"on": "2026-11-17"}, listed=False)
    assert "도구 목록은 오지만" in measure.retired_why({"on": "2026-11-17"})


def test_bearer_inside_basic_param_is_not_bearer_challenge(monkeypatch):
    """`Basic realm="Bearer Proxy"`의 매개변수 속 낱말을 Bearer 도전으로 읽지 않고, 헤더가 있으면
    '없음'이라 쓰지 않는다(predeploy codex debt afc8a96c — measure.py:330·392)."""
    basic = {"status": 403, "headers": {"www-authenticate": 'Basic realm="Bearer Proxy"'}, "raw": "<html></html>"}
    assert measure.mcp_auth_wall(basic) is False
    assert measure.mcp_auth_wall({"headers": {"www-authenticate": 'Basic realm="x", Bearer error="y"'},
                                  "raw": ""}) is True
    assert measure.mcp_auth_wall({"headers": {"www-authenticate": "bearer"}, "raw": ""}) is True
    install(monkeypatch, lambda c: (_ for _ in ()).throw(
        http_error(c["url"], 403, {"Content-Type": "text/html", "WWW-Authenticate": 'Basic realm="Bearer Proxy"'},
                   WAF_HTML)))
    out = measure.measure_remote("https://proxy.example/mcp")
    assert out["status"] == measure.UNVERIFIED, out
    assert "WWW-Authenticate 없음" not in out["why"] and "Basic" in out["why"], out["why"]


def test_quoted_comma_and_odd_scheme_text():
    """따옴표 안 쉼표를 도전 구분자로 읽지 않고, 방식명은 토큰 문법일 때만 공개 문구에 옮긴다(predeploy codex 2026-12-11)."""
    assert measure.mcp_auth_wall({"headers": {"www-authenticate": 'Basic realm="Proxy, Bearer login"'},
                                  "raw": ""}) is False
    assert "Basic" in measure._auth_hdr_desc({"headers": {"www-authenticate": ', Basic realm="Proxy"'}})
    odd = measure._auth_hdr_desc({"headers": {"www-authenticate": "<b>x</b>"}})
    assert "<b>" not in odd and "Bearer 도전이 아님" in odd


def test_scheme_name_is_ours_not_servers():
    """방식명은 알려진 방식일 때만 우리 표기로 — 서버 문자열(`ProxyBlocked/invalid`·긴 값)을 복사하지 않는다."""
    for h in ("ProxyBlocked/invalid", "X" * 40, "Basic/evil"):
        assert measure._auth_hdr_desc({"headers": {"www-authenticate": h}}) == "WWW-Authenticate가 Bearer 도전이 아님"
    assert measure._auth_hdr_desc({"headers": {"www-authenticate": 'digest realm="a"'}}).endswith("Digest 방식")
