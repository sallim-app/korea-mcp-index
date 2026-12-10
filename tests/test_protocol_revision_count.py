"""게시본의 '규약을 몇 번 바꿨나'가 PROTOCOL.md 개정 이력 표와 일치하는가 (2026-12-11 감사 F3).

계기: README·사이트가 '바꾼 적이 있으면 그 이력도 거기 있다 — 한 번 있다'를 손으로 박아
두었는데 개정 이력 표는 최초 고정 뒤 13행이었다. 횟수 주장은 표에서 센 값이어야 한다.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent


def revisions_in_protocol() -> int:
    text = (ROOT / "PROTOCOL.md").read_text(encoding="utf-8")
    sec = text.split("## 개정 이력", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]
    rows = [ln for ln in sec.splitlines() if re.match(r"\|\s*\d{4}-\d{2}-\d{2}\s*\|", ln)]
    assert rows and "최초 고정" in rows[0]
    return len(rows) - 1


def _claims(text: str) -> list[int]:
    return [int(n) for n in re.findall(r"최초 고정 뒤 (\d+)번 바꿨다", re.sub(r"<[^>]+>|\*\*", "", text))]


def test_readmes_count_matches_protocol():
    n = revisions_in_protocol()
    for name in ("README.md", "README-en.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        assert "한 번 있다" not in text, name
        assert _claims(text) == [n], f"{name}: {_claims(text)} ≠ PROTOCOL 개정 {n}행"


def test_site_count_matches_protocol():
    n = revisions_in_protocol()
    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp) / "site"
        r = subprocess.run([sys.executable, str(ROOT / "render_site.py"), "--base",
                            "https://example.test/idx", "--out", str(out)],
                           cwd=ROOT, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        found = []
        for f in out.rglob("*.html"):
            t = f.read_text(encoding="utf-8")
            assert "한 번 있다" not in t, f
            found += _claims(t)
        assert found and set(found) == {n}, f"사이트 {found} ≠ PROTOCOL 개정 {n}행"
