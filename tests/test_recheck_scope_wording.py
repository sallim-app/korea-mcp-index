"""'우리가 먼저 다시 두드리지는 않는다'가 실제 범위(채점)로 한정돼 있는가 (2026-12-11 감사 F6).

계기: README·사이트가 '우리가 먼저 다시 두드리지는 않는다. 바뀐 게 없는 서버를 주기적으로
재호출하는 것은 …부하다'라고 적었는데, 같은 문서가 매주 전수 tools/list 실호출을 명시한다.
"""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
BANNED = ("먼저 다시 두드리지는 않는다", "바뀐 게 없는 서버를 주기적으로 재호출하는")


def _check(text: str, where: str):
    for b in BANNED:
        assert b not in text, f"{where}: '{b}'"
    assert "가동 측정" in text and "매주 전수" in text, f"{where}: 가동 측정이 매주 전수라는 범위가 없다"


def test_readmes():
    for name in ("README.md", "README-en.md"):
        _check((ROOT / name).read_text(encoding="utf-8"), name)


def test_site():
    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp) / "site"
        r = subprocess.run([sys.executable, str(ROOT / "render_site.py"), "--base",
                            "https://example.test/idx", "--out", str(out)],
                           cwd=ROOT, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        hits = [f for f in out.rglob("*.html") if "고쳤다면 다시 잰다" in f.read_text(encoding="utf-8")]
        assert hits
        for f in out.rglob("*.html"):
            t = f.read_text(encoding="utf-8")
            for b in BANNED:
                assert b not in t, f"{f.name}: '{b}'"
        for f in hits:
            _check(f.read_text(encoding="utf-8"), f.name)
