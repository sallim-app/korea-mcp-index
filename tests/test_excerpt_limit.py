"""발췌 길이 상한 — LICENSE의 "발췌는 400~500자로 제한" 약속이 answers/에도 지켜지는가(2026-12-15).

계기: probes/는 probe_quality.EXCERPT(500)로 잘려 왔지만 answers/를 만드는 rounds/*/assemble.py는
답변자가 붙인 코드블록을 그대로 실어, 코드블록 783개 중 328개가 500자를 넘었다(최대 12,619자
answers/jaryo-korean-companies.md). 고치는 쪽은 LICENSE 문구가 아니라 산출물이다.
"""
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import privacy  # noqa: E402

LIMIT = 500
# 판정은 privacy의 파서와 독립된 정규식으로 한다 — 같은 파서로 자르고 같은 파서로 재면 둘이 함께 틀린다.
BLOCK = re.compile(r"^```[^\n]*\n(.*?)^```", re.S | re.M)


def _blocks(text):
    return [m.group(1).rstrip("\n") for m in BLOCK.finditer(text)]


def test_answers_code_blocks_within_license_limit():
    files = sorted((ROOT / "answers").glob("*.md"))
    assert files, "answers/가 비었다 — 판정 불가"
    over = [(f.name, len(b)) for f in files for b in _blocks(f.read_text(encoding="utf-8")) if len(b) > LIMIT]
    assert not over, f"500자 초과 발췌 {len(over)}건: {over[:5]}"


def test_clip_marks_and_is_idempotent():
    t = "앞\n```json\n" + "가" * 2000 + "\n```\n뒤\n```\n짧음\n```\n"
    r = privacy.clip_excerpts(t)
    bs = _blocks(r)
    assert len(bs[0]) <= LIMIT and bs[0].endswith(privacy.CLIP_MARK)
    assert bs[1] == "짧음"                       # 상한 안의 블록은 손대지 않는다
    assert r.startswith("앞\n```json\n") and "\n```\n뒤\n" in r
    assert privacy.clip_excerpts(r) == r          # 멱등
    # 닫히지 않은 펜스도 파일 끝까지를 본문으로 보고 자른다
    u = privacy.clip_excerpts("```\n" + "x" * 900)
    assert len(u) <= LIMIT + 4 and u.endswith(privacy.CLIP_MARK)


def test_assemble_paths_clip_excerpts(tmp_path):
    scripts = sorted((ROOT / "rounds").glob("*/assemble.py"))
    assert scripts
    for script in scripts:
        d = tmp_path / script.parent.name
        (d / "runs" / "srv").mkdir(parents=True)
        out = d / "answers"
        out.mkdir()
        (d / "skip.txt").write_text("")
        (d / "names.tsv").write_text("c\t서버\tsrv\thttps://x.example/mcp\t서버\n")
        (d / "runs" / "srv" / "r1.md").write_text("### 근거로 쓴 응답 발췌\n\n```\n" + "{\"k\":1}," * 400 + "\n```\n")
        env = dict(os.environ, MCPIDX_ROUND_DIR=str(d), MCPIDX_ANSWERS_DIR=str(out))
        r = subprocess.run([sys.executable, str(script)], env=env, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        bs = _blocks((out / "srv.md").read_text())
        assert bs and all(len(b) <= LIMIT for b in bs), script
        assert privacy.CLIP_MARK in bs[0], script
