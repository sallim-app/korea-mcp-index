"""'블라인드 채점'이 서버 신원을 가렸다는 뜻으로 읽히지 않게 공시했는가 (2026-12-11 감사 F7).

계기: PROTOCOL 2026-08-19 행은 '블라인드 채점'이라 적었지만 채점자는 rounds/*/names.tsv로
서버 등재명·URL을 그대로 받는다(우리 서버 포함). 과거 행 문구는 두고 범위를 밝힌다.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _limits_section() -> str:
    j = (ROOT / "JUDGING.md").read_text(encoding="utf-8")
    return j.split("\n## 한계", 1)[1].split("\n## ", 1)[0]


def test_judging_limits_disclose_grader_sees_server_identity():
    sec = _limits_section()
    assert "채점자는 서버 이름과 운영자(우리 서버 포함)를 알아볼 수 있다" in sec


def test_protocol_explains_what_blind_meant():
    p = (ROOT / "PROTOCOL.md").read_text(encoding="utf-8")
    row = next(ln for ln in p.splitlines() if ln.startswith("| 2026-08-19 |"))
    assert "블라인드 채점" in row  # 과거 행 문구는 그대로 둔다(추가만 한다)
    assert "'블라인드'는 서버 신원을 가렸다는 뜻이 아니다" in p


def test_grader_inputs_really_carry_names_and_urls():
    """공시의 전제가 사실인가 — 채점 입력에 등재명·주소가 실제로 있다."""
    for tsv in (ROOT / "rounds").glob("*/names.tsv"):
        first = tsv.read_text(encoding="utf-8").splitlines()[0].split("\t")
        assert "/" in first[1] and first[3].startswith("http")
