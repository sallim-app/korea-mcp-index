#!/usr/bin/env python3
"""운영 종료 안내를 돌려주는 주소를 '살아있음'으로 게시하지 않는다 (2026-12-01, 인박스 P1).

계기: `korean-law-mcp.fly.dev/mcp`는 2026-11-17 운영을 마쳤는데 initialize·tools/list에
규격대로 200을 준다(serverInfo.title "주소 이전 안내", instructions "운영을 마쳐 법령을
조회하지 않습니다", 새 주소 안내). 두드리개는 도구 목록이 읽히면 살아있음으로 쳐서
「살아있음 확인·도구 10종」으로 게시했고, 그 주소를 README에 적었을 뿐인 남의 포털
(googyosoo/korean-law-portal)을 운영 주체로 적었다.

바깥을 두드리지 않는다 — 전송은 전부 목이다.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import measure  # noqa: E402

FLY = "https://korean-law-mcp.fly.dev/mcp"
RETIRED_INFO = {"name": "korean-law", "title": "Korean Law MCP (주소 이전 안내)",
                "version": "moved-2026.11.17"}
RETIRED_INSTR = (
    "[주소 이전 안내] 이 MCP 서버 주소(https://korean-law-mcp.fly.dev/mcp)는 2026. 11. 17. "
    "운영을 마쳐 법령을 조회하지 않습니다.\n같은 서버가 https://mcp.gomdori.app/law 에서 그대로 "
    "동작합니다.\n- 안내: https://github.com/chrisryugj/korean-law-mcp\n"
    "[Moved] This endpoint was retired on 2026-11-17.")


def test_notice_extracts_date_new_address_and_operator():
    n = measure.retirement_notice(FLY, RETIRED_INFO, RETIRED_INSTR)
    assert n is not None
    assert n["on"] == "2026-11-17"
    assert n["moved_to"] == "https://mcp.gomdori.app/law"
    assert n["operator_repo"] == "chrisryugj/korean-law-mcp"


def test_english_only_notice_is_caught():
    n = measure.retirement_notice("https://a.example/mcp", {"name": "x", "version": "1"},
                                  "This endpoint has been moved to https://b.example/mcp")
    assert n and n["moved_to"] == "https://b.example/mcp" and n["on"] is None


def test_live_law_server_is_not_a_notice():
    # 법령 서버는 '폐지·종료·이전'을 업무 어휘로 쓴다 — 머리 300자 밖의 낱말로 판정하지 않는다.
    instr = ("한국 법령 조회 서버. 도구 사용 순서: search_law 로 lawId 를 얻은 뒤 get_law_text. "
             + "가" * 300 + " 폐지된 법령은 후속 규정을 안내하고, 서비스 종료된 제도도 알린다.")
    assert measure.retirement_notice("https://mcp.gomdori.app/law",
                                     {"name": "korean-law", "version": "4.15.38"}, instr) is None
    assert measure.retirement_notice("https://x.example/mcp", {}, "") is None


def _fake_probe(info, instr):
    def probe(url):
        return {"ok": True, "transport": "streamable-http", "http": 200, "ms": 200,
                "raw": "", "error": None, "url": url, "needs_key": False,
                "session": {"endpoint": url, "session_id": None, "protocol": "2025-06-18",
                            "server_info": info, "instructions": instr},
                "tool_count": 10, "tools": [{"name": "search_law", "description": "x"}],
                "why": ""}
    return probe


def test_retired_endpoint_is_not_live(monkeypatch):
    monkeypatch.setattr(measure, "_probe_streamable", _fake_probe(RETIRED_INFO, RETIRED_INSTR))
    monkeypatch.setattr(measure, "_jsonrpc", lambda *a, **k: {"status": 200, "ms": 1})
    r = measure.measure_remote(FLY)
    assert r["status"] == measure.DOWN and r["reachable"] is False
    assert r["tool_count"] is None and "quality" not in r and "specs" not in r
    assert r["retired"]["moved_to"] == "https://mcp.gomdori.app/law"
    assert "운영 종료" in r["why"] and "https://mcp.gomdori.app/law" in r["why"]


def test_normal_server_stays_live(monkeypatch):
    monkeypatch.setattr(measure, "_probe_streamable",
                        _fake_probe({"name": "korean-law", "version": "4.15.38"},
                                    "한국 법령 조회 서버."))
    monkeypatch.setattr(measure, "_jsonrpc", lambda *a, **k: {"status": 200, "ms": 1})
    r = measure.measure_remote("https://mcp.gomdori.app/law")
    assert r["status"] == measure.LIVE and r["tool_count"] == 10 and "retired" not in r


def test_foreign_operator_is_disclosed():
    note = measure.retirement_notice(FLY, RETIRED_INFO, RETIRED_INSTR)
    rec = {"name": "googyosoo/korean-law-portal",
           "repo_url": "https://github.com/googyosoo/korean-law-portal",
           "remote": {"retired": dict(note), "why": measure.retired_why(note)}}
    measure.attribute_retired(rec)
    assert rec["remote"]["retired"]["not_this_repo"] is True
    assert "chrisryugj/korean-law-mcp" in rec["remote"]["why"]
    assert "이 저장소의 서버가 아니다" in rec["remote"]["why"]
    # 자기 저장소의 종료 안내는 남의 것으로 적지 않는다.
    own = {"name": "chrisryugj/korean-law-mcp",
           "repo_url": "https://github.com/chrisryugj/korean-law-mcp",
           "remote": {"retired": dict(note), "why": "x"}}
    measure.attribute_retired(own)
    assert "not_this_repo" not in own["remote"]["retired"] and own["remote"]["why"] == "x"


def test_business_wording_and_future_notice_are_not_retired():
    # predeploy codex 2026-12-01: 업무 문구·미래 예고로 성공한 tools/list를 버리지 않는다.
    assert measure.retirement_notice(
        "https://x.example/mcp", {"name": "biz", "version": "1.0"},
        "서비스 종료 이력과 운영 종료 공고를 조회한다. 주소 이전 신고 절차도 안내한다.") is None
    assert measure.retirement_notice(
        "https://x.example/mcp", {"name": "x", "version": "1"},
        "이 주소는 2099. 1. 1. 운영을 마칩니다. 새 주소 https://y.example/mcp 로 바꾸세요.",
        today="2026-12-01") is None


def test_moved_to_prefers_context_and_strips_secrets():
    instr = ("[안내] 이 주소는 2026. 11. 17. 운영을 마쳤습니다. 문의 https://help.example/faq "
             "커넥터 주소를 https://new.example/law?oc=SECRET 로 바꾸세요. "
             "참고 https://github.com/a/one 와 https://github.com/b/two")
    n = measure.retirement_notice("https://old.example/mcp?oc=K", {"name": "x"}, instr,
                                  today="2026-12-01")
    assert n["moved_to"] == "https://new.example/law"
    assert "evidence" not in n and "SECRET" not in (n["moved_to"] or "")
    assert n["operator_repo"] is None          # 저장소가 둘이면 운영 저장소를 단정하지 않는다


def test_same_host_new_path_is_moved_to():
    n = measure.retirement_notice("https://h.example/old/mcp", {"name": "x"},
                                  "This endpoint has been moved to https://h.example/new/mcp now")
    assert n["moved_to"] == "https://h.example/new/mcp"


def test_legacy_sse_carries_notice(monkeypatch):
    def sse(url):
        return {"ok": True, "transport": "sse", "http": 200, "ms": 5, "raw": "", "error": None,
                "url": url, "needs_key": False, "tool_count": 10, "tools": [{"name": "t"}],
                "why": "", "session": {"server_info": RETIRED_INFO, "instructions": RETIRED_INSTR,
                                       "protocol": "2024-11-05"}}
    monkeypatch.setattr(measure, "_probe_streamable",
                        lambda url: {"ok": False, "http": 405, "transport": "streamable-http",
                                     "ms": 1, "raw": "", "error": None, "url": url})
    monkeypatch.setattr(measure, "_probe_legacy_sse", sse)
    monkeypatch.setattr(measure.time, "sleep", lambda *_: None)
    r = measure.measure_remote(FLY)
    assert r["status"] == measure.DOWN and r["retired"]["on"] == "2026-11-17"


def test_round2_edges():
    # '운영을 종료했습니다'도 종료다.
    assert measure.retirement_notice("https://a.example/mcp", {"name": "x"},
                                     "이 주소는 운영을 종료했습니다.", today="2026-12-01")
    # 종료일은 종료 문구가 있는 문장의 날짜 — 앞선 버전 날짜(2025-01-02)를 쓰지 않는다.
    n = measure.retirement_notice("https://a.example/mcp", {"name": "x"},
                                  "v2 2025-01-02 배포.\n이 주소는 2026. 11. 17. 운영을 마쳤습니다.",
                                  today="2026-12-01")
    assert n["on"] == "2026-11-17"
    # '문의는 X에서'는 이전 주소가 아니다.
    n = measure.retirement_notice("https://a.example/mcp", {"name": "x"},
                                  "운영을 마쳤습니다. 문의는 https://help.example/q 에서 받습니다.",
                                  today="2026-12-01")
    assert n["moved_to"] is None
    # 서버 이름을 담지 않은 참고 링크 하나로 운영 저장소를 단정하지 않는다.
    n = measure.retirement_notice("https://a.example/mcp", {"name": "korean-law"},
                                  "운영을 마쳤습니다. 참고 https://github.com/someone/awesome-mcp",
                                  today="2026-12-01")
    assert n["operator_repo"] is None
    # 사용자 정보는 이전 주소에서 뗀다.
    n = measure.retirement_notice("https://a.example/mcp", {"name": "x"},
                                  "운영을 마쳤습니다. 주소를 https://u:p@b.example/mcp 로 바꾸세요.",
                                  today="2026-12-01")
    assert n["moved_to"] == "https://b.example/mcp"


def test_round3_edges():
    # 업무 문구 '서비스를 종료했는지 조회'는 자기 종료 선언이 아니다.
    assert measure.retirement_notice("https://a.example/mcp", {"name": "x"},
                                     "기관이 서비스를 종료했는지 조회합니다.") is None
    n = measure.retirement_notice("https://a.example/mcp", {"name": "x"},
                                  "운영을 마쳤습니다. 문의는 https://help.example/q 에서 그대로 받습니다. "
                                  "새 주소는 https://b.example/mcp 입니다.", today="2026-12-01")
    assert n["moved_to"] == "https://b.example/mcp"
    n = measure.retirement_notice("https://a.example/mcp", {"name": "x"},
                                  "운영을 마쳤습니다. 주소를 https://[2001:db8::1]:8443/mcp 로 바꾸세요.",
                                  today="2026-12-01")
    assert n["moved_to"] == "https://[2001:db8::1]:8443/mcp"
    n = measure.retirement_notice("https://a.example/mcp", {"name": "korean-law"},
                                  "운영을 마쳤습니다. 예제 https://github.com/a/korean-law-examples",
                                  today="2026-12-01")
    assert n["operator_repo"] is None


# ── predeploy codex debt afc8a96c measure.py:644 (T-2026W50-66) ───────────────
def _on(info, instr):
    n = measure.retirement_notice("https://x.example/mcp", info, instr, today="2026-12-11")
    return n["on"] if n else "NOT_RETIRED"


def test_title_notice_reads_date_from_end_sentence_not_first_body_date():
    # 출시일(과거)이 예고일(미래)보다 먼저 나와도 종료 문장의 날짜를 읽는다 → 예고는 종료가 아니다.
    info = {"name": "x", "title": "운영 종료 안내", "version": "1"}
    assert _on(info, "2025-01-01 출시했습니다. 이 서버는 2099-01-01에 운영을 종료합니다.") == "NOT_RETIRED"
    assert _on(info, "Released 2025-01-01. Will be retired on 2099-01-01.") == "NOT_RETIRED"


def test_marker_date_beats_unrelated_future_body_date():
    # 제목·버전 자기표지의 지난 종료일이 본문의 다음 점검일(미래)보다 우선한다.
    assert _on({"name": "x", "title": "운영 종료 안내 2026-11-17", "version": "1"},
               "다음 점검일 2099-01-01 입니다.") == "2026-11-17"
    assert _on({"name": "x", "version": "moved-2026.11.17"},
               "Next maintenance 2099-01-01. [Moved] see the new address.") == "2026-11-17"


def test_marker_future_date_is_still_a_notice_not_retirement():
    assert _on({"name": "x", "version": "moved-2099-01-01"},
               "[Moved] This endpoint was retired.") == "NOT_RETIRED"


def test_korean_dotted_date_stays_in_its_sentence():
    assert _on({"name": "x", "version": "1"},
               "[안내] 이 주소는 2026. 11. 17. 운영을 마쳤습니다. 문의") == "2026-11-17"
    assert _on({"name": "x", "version": "1"},
               "v2 2099-01-02 배포. 이 주소는 2026-11-17 운영을 종료했습니다.") == "2026-11-17"


def test_codex_round2_cases():
    # 제목의 출시일 토막은 종료일이 아니다 → 본문의 미래 예고를 읽는다.
    assert _on({"name": "x", "title": "2025-01-02 출시 · 운영 종료 안내", "version": "1"},
               "2099-01-01에 운영을 종료합니다.") == "NOT_RETIRED"
    # 점 날짜가 영문 문장을 끝맺으면 경계다.
    assert _on({"name": "x", "title": "운영 종료 안내", "version": "1"},
               "Released 2025. 1. 2. This endpoint will be retired on 2099-01-01.") == "NOT_RETIRED"
    # 날짜 없는 완료형 선언 뒤의 업무 문장 날짜로 종료를 무르지 않는다.
    assert _on({"name": "x", "version": "1"},
               "This endpoint was retired. Use the move tool introduced on 2099-01-01.") is None


def test_repeated_end_words_stay_linear():
    import time
    instr = "[Moved] 안내\n" + "운영을 종료 예정\n" * 20000
    t = time.time()
    measure.retirement_notice("https://x.example/mcp", {"name": "x", "version": "1"}, instr,
                              today="2026-12-11")
    assert time.time() - t < 2


def test_codex_round3_cases():
    # 괄호 속 예고일은 제목 표지와 같은 토막이다.
    assert _on({"name": "x", "title": "운영 종료 안내 (2099-01-01)", "version": "1"}, "") == "NOT_RETIRED"
    # '[Moved]' 머리표만 있고 날짜는 예고문에 있으면 예고일을 읽는다.
    assert _on({"name": "x", "version": "1"},
               "[Moved]\nThis endpoint will be retired on 2099-01-01.") == "NOT_RETIRED"
    # 표지가 뒤에 붙은 version('2026-11-17 (retired notice)')의 날짜는 제목 예고일을 못 이긴다.
    assert _on({"name": "x", "title": "운영 종료 안내 (2099-01-01)",
                "version": "2026-11-17 (retired notice)"}, "") == "NOT_RETIRED"
    # 300자 뒤의 날짜 없는 완료형 선언도 다른 주소의 예고일로 무르지 않는다.
    assert _on({"name": "x", "version": "1"},
               "[Moved]\n" + "설명 " * 200 + "\nThis endpoint has been retired.\n"
               "The replacement endpoint will move on 2099-01-01.") is None
    # 미래형 'will move'의 날짜도 읽는다.
    assert _on({"name": "x", "title": "Endpoint moved", "version": "1"},
               "This endpoint will move on 2099-01-01.") == "NOT_RETIRED"


def test_codex_round4_cases():
    # version 자기표지 날짜가 제목 괄호 속 출시일보다 먼저다(predeploy codex 61b14096 :723).
    assert _on({"name": "x", "title": "MCP (2099-01-01 출시) 운영 종료 안내",
                "version": "retired-2026-11-17"}, "") == "2026-11-17"
    # 날짜 없는 완료형 선언은 다른 주소의 예고일로 무르지 않는다(:735) — 종료, 날짜 미상.
    assert _on({"name": "x", "version": "1"},
               "This endpoint has been retired.\nThe replacement endpoint will move on 2099-01-01.") is None
    # 머리표 '[Moved]'만 있으면 종전대로 예고문 날짜를 읽는다(3회차 회귀 유지).
    assert _on({"name": "x", "version": "1"},
               "[Moved]\nThis endpoint will be retired on 2099-01-01.") == "NOT_RETIRED"
    # 다른 주소를 주어로 한 날짜 없는 완료형은 이 주소의 예고일을 막지 않는다(4회차 :747).
    assert _on({"name": "x", "title": "운영 종료 안내", "version": "1"},
               "This endpoint will be retired on 2099-01-01.\n" + "설명 " * 200 +
               "\nThe legacy endpoint has been retired.") == "NOT_RETIRED"
    # 'The endpoint has been retired.'는 이 주소의 선언이다(5회차 :753).
    assert _on({"name": "x", "version": "1"},
               "The endpoint has been retired.\nThe replacement will be retired on 2099-01-01.") is None
