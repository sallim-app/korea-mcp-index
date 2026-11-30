#!/usr/bin/env python3
"""유료 공시 축 범위 공시 회귀 (2026-12-01 야간 감사 레인1).

① 측정 지점: 같은 /method 페이지가 "한국 한 곳"과 "한국 두 곳"을 동시에 말했다.
   측정은 naru 단일 실행(quant 2026-08-22 정지)이라 "두 곳"은 남의 서버에 대한 부정 판정
   ('죽음'·'확인 못 함')의 신뢰를 부풀리는 쪽으로 틀린 문구였다.
② 유료 공시 축: /health의 tools.free 형식(우리 서버 형식)만 세면서 "스스로 공시한 서버
   1건, 그 1건이 우리다"라고만 적어, 남의 서버가 다른 방식으로 한 공시를 0으로 읽게 했다.
   축의 범위를 같은 칸에서 밝혀야 한다.
"""
import pathlib
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from test_site import build  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _site_text():
    tmp = tempfile.TemporaryDirectory()
    r, out = build(tmp.name)
    assert r.returncode == 0, r.stderr
    return tmp, out


def test_paid_disclosure_scope_is_stated():
    tmp, out = _site_text()
    with tmp:
        idx = (out / "index.html").read_text(encoding="utf-8")
        if "무료 한도" in idx:
            assert "/health" in idx and "x402" in idx, \
                "유료 공시 축이 /health 형식만 센다는 범위가 안 적혔다"
            assert "스스로 공시한 서버" not in idx


def test_readme_generator_states_paid_scope():
    src = (ROOT / "render_readme.py").read_text(encoding="utf-8")
    assert "`/health`로 도구 수를 공시한 서버" in src
