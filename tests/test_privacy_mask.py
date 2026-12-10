"""개인정보 패턴 마스킹 — LICENSE의 약속이 answers/ 에도 지켜지는가(2026-12-11 야간 감사 F1).

계기: 마스킹 함수가 probe_quality.py에만 있었고 answers/를 만드는 rounds/*/assemble.py는
답변 원문을 그대로 써서 answers/golftop-booking.md에 '실명 010-xxxx-xxxx'가 5줄 실렸다.
"""
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import privacy  # noqa: E402

# 휴대전화: 숫자 경계 안의 01X-XXX(X)-XXXX (하이픈·공백·점·붙여쓰기)
PHONE = re.compile(r"(?<!\d)01[016-9][- .]?\d{3,4}[- .]?\d{4}(?!\d)")


def test_answers_have_no_mobile_numbers():
    hits = []
    for f in sorted((ROOT / "answers").rglob("*.md")):
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if PHONE.search(line):
                hits.append(f"{f.relative_to(ROOT)}:{n}")
    assert not hits, f"answers/에 휴대전화 패턴 {len(hits)}건: {hits[:5]}"


def test_mask_hides_phone_but_not_long_numbers():
    assert privacy.mask("홍길동 010-1234-5678") == "홍길동 [전화]"
    assert privacy.mask("01098765432") == "[전화]"
    # 시가총액·밀리초 타임스탬프 한가운데를 전화번호로 잘라 먹지 않는다
    for n in ("142019702931000", "1783382400000", "2280081850368"):
        assert privacy.mask(n) == n
    assert privacy.mask("900101-1234567") == "[주민번호]"


def test_probe_quality_uses_shared_mask():
    import probe_quality
    assert probe_quality.mask is privacy.mask


def test_assemble_paths_go_through_mask(tmp_path):
    for script in sorted((ROOT / "rounds").glob("*/assemble.py")):
        d = tmp_path / script.parent.name
        (d / "runs" / "srv").mkdir(parents=True)
        out = d / "answers"
        out.mkdir()
        (d / "skip.txt").write_text("")
        (d / "names.tsv").write_text("c\t서버\tsrv\thttps://x.example/mcp\t서버\n")
        (d / "runs" / "srv" / "r1.md").write_text("예약: 담당 매니저 전화 — 이순신 010-9876-5432\n")
        env = dict(os.environ, MCPIDX_ROUND_DIR=str(d), MCPIDX_ANSWERS_DIR=str(out))
        r = subprocess.run([sys.executable, str(script)], env=env, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        text = (out / "srv.md").read_text()
        assert "이순신 [전화]" in text and not PHONE.search(text), script
