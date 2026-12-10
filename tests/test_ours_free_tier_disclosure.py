"""우리 서버 무료 한도 자기공시가 README와 PROTOCOL에서 같은 값인가 (2026-12-11 감사 F5).

계기: PROTOCOL 운영자 자기공시가 '이메일 사전등록으로 100콜. 도구 47종 중 10종 유료'로
남아 있었다 — 라이브 /health는 total 57·free 47·paid 10이고 사전등록 프로모션은 2026-08-31
종료. README(측정값 파생)는 57종으로 맞았다. 바깥을 두드리지 않는다 — 두 문서를 대조한다.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _row(text: str, head: str) -> str:
    return next(ln for ln in text.splitlines() if ln.startswith(head))


def test_total_tools_match_between_protocol_and_readme():
    proto = _row((ROOT / "PROTOCOL.md").read_text(encoding="utf-8"), "| `무료 한도` |")
    readme = _row((ROOT / "README.md").read_text(encoding="utf-8"), "| 무료 한도 |")
    p = re.findall(r"도구 (\d+)종 중 \*\*(\d+)종", proto)
    r = re.findall(r"도구 (\d+)종 중 \*\*(\d+)종", readme)
    assert p and r and p == r, f"PROTOCOL {p} ≠ README {r}"


def test_no_expired_preregistration_claim():
    proto = (ROOT / "PROTOCOL.md").read_text(encoding="utf-8")
    assert "사전등록으로 100콜" not in proto
