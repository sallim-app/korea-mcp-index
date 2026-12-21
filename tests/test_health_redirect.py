"""유료 공시(`/health`) 조회는 `/health`로 가는 리다이렉트만 따라간다 (2026-12-21).

계기: apick.app 309곳(12-20 회차 원격 694건 중 최대 호스트)이 `/mcp/<서버>/health`에
302 `Location: /error`를 준다. 종전엔 그 오류 HTML을 한 번 더 받아 파싱에 실패하고
`disclosed: False`로 적었다 — 판정은 같은데 서버당 요청이 1건 더 나갔다.
이 회귀는 ① 다른 경로 리다이렉트는 따라가지 않고(요청 1건) 판정이 같으며 ② `/health`로
가는 리다이렉트는 종전대로 따라가 공시를 읽는지를 고정한다.
"""
import http.server
import json
import pathlib
import sys
import threading

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import measure  # noqa: E402

HEALTH = {"tools": {"total": 3, "free": 2, "paid": 1}}


class _H(http.server.BaseHTTPRequestHandler):
    hits: list = []

    def log_message(self, *a):
        pass

    def do_GET(self):
        _H.hits.append(self.path)
        if self.path == "/a/mcp/health":            # apick 모양: 다른 경로로 보낸다
            self.send_response(302)
            self.send_header("Location", "/error")
            self.end_headers()
        elif self.path == "/b/mcp/health":          # 경로 이전: /health로 보낸다
            self.send_response(308)
            self.send_header("Location", "/b/v2/health")
            self.end_headers()
        elif self.path in ("/b/v2/health", "/error"):
            # /error도 공시 모양 JSON을 준다 — 따라가면 disclosed가 True로 뒤집혀 회귀가 운다
            body = json.dumps(HEALTH).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()


@pytest.fixture
def srv():
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _H)
    t = threading.Thread(target=s.serve_forever, daemon=True)
    t.start()
    _H.hits = []
    yield f"http://127.0.0.1:{s.server_address[1]}"
    s.shutdown()


def test_redirect_to_other_path_is_not_followed(srv):
    got = measure.measure_paid_disclosure(srv + "/a/mcp")
    assert got == {"disclosed": False}
    assert _H.hits == ["/a/mcp/health"], f"/health 밖으로 따라갔다: {_H.hits}"


def test_redirect_to_health_is_still_followed(srv):
    got = measure.measure_paid_disclosure(srv + "/b/mcp?via=x")
    assert got == {"disclosed": True, "total": 3, "free": 2, "paid": 1}
    assert _H.hits == ["/b/mcp/health", "/b/v2/health"]


def test_mcp_calls_keep_their_own_redirect_rule():
    """이 좁힘은 `/health` 조회에만 걸린다 — MCP 호출(`_request`)은 전역 urlopen + 자체
    307·308 추종을 그대로 쓴다(새는 것 방지)."""
    import inspect
    src = inspect.getsource(measure._request)
    assert "_HEALTH_OPENER" not in src and "urllib.request.urlopen(" in src
    assert urllib_default_has_no_health_handler()


def urllib_default_has_no_health_handler():
    import urllib.request as ur
    op = ur._opener
    return op is None or not any(isinstance(h, measure._HealthOnlyRedirect) for h in op.handlers)
