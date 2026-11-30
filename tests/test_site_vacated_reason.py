#!/usr/bin/env python3
"""빠진 등수 사유 — 사이트판 (2026-12-01 야간 감사, predeploy codex 지적).

README는 36d2432에서 '응답은 하는데 도구 목록을 못 본' 셋째 갈래를 넣었는데 사이트
렌더러엔 없어, 후보에 그대로 있는 com.nmjib/nmjib(HTTP 403)을 같은 페이지 안에서
'인증 필요'와 '이번 주 후보에서 빠졌다'로 동시에 적었다. 남의 제품에 대한 거짓 진술이다.
"""
import json
import pathlib
import re
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from test_site import build  # noqa: E402


def test_unmeasured_vacated_rank_is_not_called_dropped():
    with tempfile.TemporaryDirectory() as tmp:
        r, out = build(tmp)
        assert r.returncode == 0, r.stderr
        m = json.loads((out / "index.json").read_text(encoding="utf-8"))
        unm = {s["name"].split("/")[-1] for s in m["servers"] if s["bucket"] == "unmeasurable"}
        bad = []
        for p in out.rglob("*.html"):
            t = re.sub(r"<[^>]+>", " ", p.read_text(encoding="utf-8"))
            for mm in re.finditer(r"(\S+)\(이번 주 후보에서 빠졌다\)", t):
                if mm.group(1).split("/")[-1] in unm:
                    bad.append((p.name, mm.group(1)))
        assert not bad, f"후보에 있는 측정 못 함 서버를 '후보에서 빠졌다'로 적었다: {bad[:3]}"
        # 금지 문구만 보면 안내가 통째로 사라져도 통과한다 — 셋째 갈래 사유가 실제로 찍히는지도 본다.
        vac_unm = [n for n in json.loads((out / "index.json").read_text(encoding="utf-8"))["servers"]
                   if n["bucket"] == "unmeasurable" and n.get("rank_in_category")
                   and not n.get("rank_is_current")]
        if vac_unm:
            idx = re.sub(r"<[^>]+>", " ", (out / "index.html").read_text(encoding="utf-8"))
            assert "응답은 했지만 비교할 도구 값을 못 얻음" in idx
