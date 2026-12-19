#!/usr/bin/env python3
"""채점 뒤 도구 목록이 바뀐 서버의 순위 줄 공시 (2026-12-20, tool_drift.py).

계기: io.boim/vendors가 2026-12-16 입찰·조달 도구를 종료해 도구가 6→5개가 됐는데, 순위 줄
문장은 11-03 채점 기록이라 "공공 입찰공고를 찾는 서버"로 남아 다음 채점(2027-01-05)까지 없어진
기능을 광고할 상태였다. 문장은 고치지 않고 그 뒤 바뀐 사실을 붙인다 — 비교 기록이 없으면
공시하지 않되 센다(못 봄 ≠ 같음).

픽스처는 boim 실물의 도구 이름을 쓴다(12-13 측정 6종, 종료된 것은 find_public_bids).
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import tool_drift  # noqa: E402
from render_readme import clip  # noqa: E402

BOIM = "io.boim/vendors"
SIX = ["search_vendors", "get_vendor", "find_local_shops", "find_public_bids",
       "find_businesses", "list_categories"]
FIVE = [n for n in SIX if n != "find_public_bids"]
WHY = ("〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 "
       "조달청 나라장터 납품 실적·국세청 사업자 상태로 만든 업체 카드와 공공 입찰공고·상가 데이터를 "
       "찾는 서버로, 출처·기준일 표기가 충실하다.")


def _rounds(tmp_path, *names, date="2026-11-03"):
    d = tmp_path / "rounds" / date
    d.mkdir(parents=True)
    (d / "targets.tsv").write_text(
        "".join(f"공공데이터·행정\t{n}\tslug\thttps://x/mcp\t1\t\n" for n in names), encoding="utf-8")
    return tmp_path / "rounds"


def _item(name, names=None, count=None):
    rm = {"reachable": True, "tool_count": len(names) if names is not None else count}
    if names is not None:
        rm["tool_names"] = sorted(names)
    return {"name": name, "remote": rm}


def _snap(mapping):
    return lambda r: {n: tool_drift._tools_of(i) for n, i in mapping.items()}


def test_changed_tool_set_is_disclosed(tmp_path):
    rd = _rounds(tmp_path, BOIM)
    drift, none = tool_drift.compute(
        [BOIM], [_item(BOIM, FIVE)], rounds_dir=rd, snapshot=_snap({BOIM: _item(BOIM, SIX)}))
    assert BOIM in drift and BOIM not in none
    info = drift[BOIM]
    assert (info["then"], info["now"], info["removed"], info["added"]) == (6, 5, ["find_public_bids"], [])
    line = tool_drift.render_why(WHY, info, 300, clip)
    # 기존 〔다시 묻지 않았다〕 표지 안에 이어 쓴다 — 표지가 둘이 되지 않는다.
    assert line.count("〔") == 1 and line.startswith("〔2026-12-01 회차에서 다시 묻지 않았다")
    head = line.split("〕")[0]
    assert "2026-11-03 채점" in head
    assert "그 뒤 도구 목록이 바뀌었다(6→5 · 빠짐: find_public_bids)" in head
    assert "다음 채점 회차에서 다시 묻는다" in head
    # 채점 문장은 고치지 않는다.
    assert "공공 입찰공고" in line


def test_same_name_count_but_renamed_tool_is_still_a_change(tmp_path):
    """개수만 보면 놓친다 — 이름 집합으로 비교한다."""
    rd = _rounds(tmp_path, BOIM)
    swapped = FIVE + ["find_tenders"]
    drift, _ = tool_drift.compute(
        [BOIM], [_item(BOIM, swapped)], rounds_dir=rd, snapshot=_snap({BOIM: _item(BOIM, SIX)}))
    assert drift[BOIM]["removed"] == ["find_public_bids"] and drift[BOIM]["added"] == ["find_tenders"]


def test_unchanged_tool_set_has_no_disclosure(tmp_path):
    rd = _rounds(tmp_path, BOIM)
    drift, none = tool_drift.compute(
        [BOIM], [_item(BOIM, list(reversed(SIX)))], rounds_dir=rd,
        snapshot=_snap({BOIM: _item(BOIM, SIX)}))
    assert not drift and not none
    assert tool_drift.render_why(WHY, drift.get(BOIM), 300, clip) == clip(WHY, 300)


def test_fresh_grade_gets_its_own_marker(tmp_path):
    rd = _rounds(tmp_path, BOIM, date="2026-12-01")
    drift, _ = tool_drift.compute(
        [BOIM], [_item(BOIM, FIVE)], rounds_dir=rd, snapshot=_snap({BOIM: _item(BOIM, SIX)}))
    line = tool_drift.render_why("공공 입찰공고를 찾는 서버다.", drift[BOIM], 300, clip)
    assert line.startswith("〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 목록이 바뀌었다(6→5")


def test_no_record_is_counted_not_disclosed(tmp_path):
    """회차를 모르거나 그 회차 도구 기록이 없거나, 이름 없이 개수만 같으면 공시하지 않고 센다."""
    rd = _rounds(tmp_path, BOIM, "a/b", "c/d")
    items = [_item(BOIM, FIVE), _item("a/b", FIVE), _item("c/d", None, count=None),
             _item("x/never-graded", FIVE)]
    snap = _snap({BOIM: _item(BOIM, None, count=5), "c/d": _item("c/d", SIX)})
    drift, none = tool_drift.compute([BOIM, "a/b", "c/d", "x/never-graded"], items,
                                     rounds_dir=rd, snapshot=snap)
    assert not drift
    assert none == {BOIM: tool_drift.NAMES_UNKNOWN, "a/b": tool_drift.NO_THEN,
                    "c/d": tool_drift.NO_NOW, "x/never-graded": tool_drift.NO_ROUND}
    assert tool_drift.summary(none).startswith("비교 기록 없음 4건")


def test_count_only_record_discloses_count_without_inventing_names(tmp_path):
    """12-20 이전 측정은 개수만 남겼다 — 개수가 다르면 공시하되 이름은 지어내지 않는다."""
    rd = _rounds(tmp_path, BOIM)
    drift, _ = tool_drift.compute(
        [BOIM], [_item(BOIM, FIVE)], rounds_dir=rd,
        snapshot=_snap({BOIM: _item(BOIM, None, count=6)}))
    t = tool_drift.change_text(drift[BOIM])
    assert "6→5" in t and "빠짐" not in t and "이름 기록이 없어" in t


def test_noresp_round_does_not_own_the_sentence(tmp_path):
    """대상이었어도 응답 없어 채점 못 한 회차는 그 서버 문장의 회차가 아니다."""
    _rounds(tmp_path, BOIM, date="2026-11-03")
    rd = _rounds(tmp_path, BOIM, date="2026-12-01")
    (rd / "2026-12-01" / "noresp.json").write_text(json.dumps({BOIM: "무응답"}), encoding="utf-8")
    assert tool_drift.round_index(rd)[BOIM] == "2026-11-03"


def test_renamed_server_is_found_under_both_names(tmp_path):
    rd = _rounds(tmp_path, "new/name")      # targets.tsv 둘째 열은 측정(지금) 이름
    drift, none = tool_drift.compute(
        ["old/name"], [_item("new/name", FIVE)], rounds_dir=rd,
        snapshot=_snap({"new/name": _item("new/name", SIX)}), renamed={"new/name": "old/name"})
    assert not none and drift["old/name"] is drift["new/name"]


def test_long_disclosure_is_never_clipped():
    info = {"graded": "2026-11-03", "then": 60, "now": 5, "names_known": True,
            "removed": [f"tool_{i:02d}" for i in range(55)], "added": []}
    head, _ = tool_drift.split_why(WHY, info)
    assert tool_drift.render_why(WHY, info, 110, clip).startswith(head)


def test_measure_records_tool_names():
    """이름이 measured.json에 남아야 다음 회차부터 이름으로 비교된다."""
    import measure
    src = (ROOT / "measure.py").read_text(encoding="utf-8")
    assert 'live["tool_names"]' in src
    assert hasattr(measure, "tool_specs")
