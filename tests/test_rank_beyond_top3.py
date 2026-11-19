#!/usr/bin/env python3
"""채점받은 4위 이하가 '채점하지 않았다'로 게시되던 결함의 회귀 (2026-10-11).

계기: `rebuild_ranking.py`가 `"top": top[:3]`만 등수 레코드로 넘겼고 렌더러(사이트·README·
index.json)는 `top`만 읽었다. 그래서 실제로 채점받아 분야 4위가 된 서버가 공개면에서
"답변 품질을 채점하지 않았다 — 못 재서이지 나빠서가 아니다"로 나가고, index.json엔
rank_in_category=null·fact_errors=null로 나갔다(2026-10-07 감사·2026-10-11 라이브 재확인:
MosslandOpenDevs/alpha 금융 4위·사실오류 1 등 3건). **잰 것을 안 쟀다고 공시**한 셈이다.

불변식(시점 사실을 박지 않는다 — 특정 서버 이름 대신 원자료 grades/에서 파생):
  grades/의 `권장순위`에 오른 서버(분야 교정 제외)는 전부 ranking.json에 등수·사실오류
  레코드를 갖고, 사이트·index.json·README에서 '채점됨'으로 나간다.
"""
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
BASE = "https://example.test/idx"


def _graded_ranks() -> dict[str, tuple[str, int, int]]:
    """grades/에서 직접: name → (분야, 등수, 사실오류 건수). rebuild_ranking과 같은 규칙."""
    from observed import MISFILED
    out = {}
    for f in sorted((ROOT / "grades").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if "servers" not in d:
            continue
        by = {s["server"]: s for s in d["servers"]}
        n = 0
        for name in d.get("권장순위") or []:
            s = by.get(name)
            if not s or name in MISFILED:
                continue
            n += 1
            errs = sum(len(q.get("사실오류") or []) for q in s["questions"])
            out[name] = (d["category"], n, errs)
    return out


def _shown_as(name: str) -> str:
    """채점 당시 이름 → 이번 주 표에 실린 이름(observed.RENAMED — 손으로 적은 쌍 + 원장 주소로
    이은 쌍). 개명한 서버의 등수 줄은 **지금 이름**으로 나간다(2026-10-31: 4위
    `MosslandOpenDevs/alpha`가 같은 주소의 레지스트리 이름 `land.moss/alpha-mcp`로 잡혔다).
    옛 이름으로 찾으면 총평 문단에 남은 옛 이름에 걸려 '등수 줄이 없다'로 거짓 실패하고,
    반대로 개명 서버를 건너뛰면 이 회귀가 그 서버를 영영 안 본다."""
    from observed import RENAMED
    back = {old: new for new, old in RENAMED.items()}
    return back.get(name, name)


def test_ranking_json_keeps_every_graded_rank():
    """ranking.json이 3위까지만 레코드를 갖고 나머지를 이름만 남기면 렌더러가 미채점으로 읽는다."""
    rk = json.loads((ROOT / "ranking.json").read_text(encoding="utf-8"))["items"]
    for v in rk.values():
        recs = {t["name"] for t in v["top"]}
        missing = [n for n in v.get("전체순위") or [] if n not in recs]
        assert not missing, f"{v['category']}: 전체순위엔 있는데 등수 레코드가 없다 {missing}"


def test_graded_below_top3_published_as_graded():
    graded = _graded_ranks()
    deep = {n: v for n, v in graded.items() if v[1] > 3}
    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp) / "site"
        r = subprocess.run([sys.executable, str(ROOT / "render_site.py"),
                            "--base", BASE, "--out", str(out)],
                           cwd=ROOT, capture_output=True, text=True, check=False)
        assert r.returncode == 0, r.stderr
        idx = json.loads((out / "index.json").read_text(encoding="utf-8"))
        rows = {s["name"]: s for s in idx["servers"]}
        bad = []
        for name, (_cat, rank, errs) in graded.items():
            s = rows.get(_shown_as(name))
            if not s:
                continue  # 이번 주 목록에 없는 서버(개명·소멸)는 이 회귀의 대상이 아니다
            if s["rank_in_category"] != rank or s["fact_errors"] != errs:
                bad.append((name, rank, errs, s["rank_in_category"], s["fact_errors"]))
        assert not bad, f"index.json 등수·사실오류가 grades/와 다르다(이름·기대·실제): {bad}"
        for name, (_cat, rank, _errs) in deep.items():
            s = rows.get(_shown_as(name))
            if not s:
                continue
            page = out / s["page"][len(BASE):].lstrip("/")
            if not page.suffix:
                page = page.with_suffix(".html")
            html = page.read_text(encoding="utf-8")
            assert "답변 품질을 채점하지 않았다" not in html, f"{name}: 채점받았는데 미채점 문구"
            assert f"<strong>{rank}위</strong>" in html, f"{name}: 페이지에 {rank}위가 없다"


def test_readme_ranks_below_top3():
    """README 순위 줄에 4위 이하도 번호로 나가고, '채점하지 않은' 접힘에 들어가지 않는다."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    import render_readme
    for name, (_cat, rank, _errs) in _graded_ranks().items():
        name = _shown_as(name)
        if rank <= 3 or f"[{render_readme.disp(name)}]" not in readme \
                and render_readme.disp(name) not in readme:
            continue
        # 이번 주 가동 확인 못 한 채점 서버는 순위 줄 대신 「빠진 등수」 줄에 이름이 나온다
        # (render_readme 「빠진 등수」, 2026-11-15 SongT-50 503) — 그 줄이 그 등수를 공시한다.
        if re.search(rf"빠진 등수.*?{rank}위 {re.escape(render_readme.disp(name))}\(", readme):
            continue
        assert re.search(rf"^{rank}\. \*\*{re.escape(render_readme.disp(name))}\*\*",
                         readme, re.M), f"{name}: README 순위 줄에 {rank}위가 없다"
        for blk in re.findall(r"<details><summary>채점하지 않은.*?</details>", readme, re.S):
            # 이름 경계로 본다(2026-11-03): `pokt-agent`가 `pokt-agent-x402` 줄 안에서 부분일치로 걸렸다.
            hit = re.search(rf"(?<![\w.-]){re.escape(render_readme.disp(name))}(?![\w.-])", blk)
            assert not hit, f"{name}: 채점받았는데 '채점하지 않은'에 있다"


def test_carried_over_ranks_say_so():
    """이번 회차에 다시 묻지 않은 서버의 등수는 순위 줄에서 그렇다고 밝힌다 (2026-11-19).

    계기: Choihello/startup-law-mcp를 분야 교정에서 법령 순위로 되돌리자(JUDGING '옮길 분야가
    없으면 순위에 둔다') 지난 회차 기록뿐인 점수가 이번 회차에 함께 물은 서버들과 같은
    순위 줄로 나갔다(codex 교차검증 지적). 시점 사실 대신 grades/의 `이번회차` 표지에서 파생한다.
    """
    from observed import MISFILED
    rk = json.loads((ROOT / "ranking.json").read_text(encoding="utf-8"))["items"]
    top = {t["name"]: t for v in rk.values() for t in v["top"]}
    seen = 0
    for f in sorted((ROOT / "grades").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        by = {s["server"]: s for s in d.get("servers") or []}
        for name in d.get("권장순위") or []:
            g = by.get(name)
            if not g or name in MISFILED or "다시 묻지 않았다" not in (g.get("이번회차") or ""):
                continue
            seen += 1
            t = top[name]
            assert t.get("이월") == g["이번회차"], name
            assert "지난 채점 회차 기록" in t["why"].split("〕")[0], name
    for name, t in top.items():
        if "이월" not in t:
            assert not t["why"].startswith("〔"), name
    assert seen, "이월 등수가 원자료에 없다 — 이 검사가 헛돌고 있다(만료되면 픽스처로 옮길 것)"
