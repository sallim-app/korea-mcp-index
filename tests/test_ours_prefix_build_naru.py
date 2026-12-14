"""자사 판별 접두사에 운영자 옛 이름공간 `build.naru/`가 들어 있는가 (2026-12-15 야간 품질 스윕 F3).

candidates.json에는 `build.naru/contract-compass`(운영자 옛 이름)가 있다. 주소 병합이
실패하는 회차엔 이 이름이 그대로 남는데, OURS에 접두사가 없으면 README 🏠·index.json
`operated_by_us`·재계산 `ours` 열이 false로 나간다 — 자기 서버를 남의 서버로 공시하는 것.
OURS는 render_readme.py와 recompute.py(공개 재계산 스크립트라 단독 실행용) 두 곳에 있으므로
두 정의가 같다는 것도 같이 고정한다.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import recompute  # noqa: E402
import render_readme  # noqa: E402


def test_build_naru_name_is_ours():
    for mod in (render_readme, recompute):
        assert "build.naru/contract-compass".startswith(mod.OURS), mod.__name__


def test_ours_definitions_agree():
    assert set(render_readme.OURS) == set(recompute.OURS)


def test_foreign_name_is_not_ours():
    assert not "io.github.someone/build.naru-clone".startswith(render_readme.OURS)
