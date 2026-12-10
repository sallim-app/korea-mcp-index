"""PROTOCOL의 `down` 정의와 개정 이력이 실제 판정 규칙을 따라가는가 (2026-12-11 감사 F4).

계기: 331643c(2026-12-01)부터 measure.py는 운영 종료 공지를 DOWN으로 판정하는데 PROTOCOL은
'down = DNS 미해결·연결 거부만'이라 적고 있었고, 같은 날 JUDGING.md에 넣은 '1회차 중단·순위
제외' 규칙도 개정 이력에 없었다.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
PROTO = (ROOT / "PROTOCOL.md").read_text(encoding="utf-8")


def _status_row() -> str:
    return next(ln for ln in PROTO.splitlines() if ln.startswith("| `status` |"))


def test_down_definition_includes_retirement():
    row = _status_row()
    down = row.split("`down` =", 1)[1]
    assert "운영 종료" in down, "PROTOCOL status 정의의 down에 운영 종료 공지가 없다"


def test_measure_still_marks_retired_as_down():
    """정의를 고친 근거가 코드에 실제로 있는가 — 코드가 바뀌면 이 문서 회귀도 같이 본다."""
    import measure
    src = (ROOT / "measure.py").read_text(encoding="utf-8")
    assert re.search(r"if retired:\s*\n\s*return \{\*\*out, .*\"status\": DOWN", src), \
        "measure.py가 운영 종료를 DOWN으로 판정하지 않는다면 PROTOCOL 정의를 되돌려라"
    assert measure.DOWN == "down"


def test_revision_log_has_both_2026_12_01_changes():
    rows = [ln for ln in PROTO.split("## 개정 이력", 1)[1].splitlines()
            if ln.startswith("| 2026-12-01 |")]
    assert any("운영 종료" in r and "down" in r for r in rows), "운영 종료→down 개정 행 없음"
    assert any("1회차에서 멈추" in r and "순위" in r for r in rows), "1회차 중단·순위 제외 개정 행 없음"
    assert all("2026-12-11에야 적었다" in r for r in rows), "늦은 등재를 행 안에 밝혀야 한다"
