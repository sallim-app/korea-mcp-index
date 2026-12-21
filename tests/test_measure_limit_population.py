#!/usr/bin/env python3
"""측정 상한이 모집단을 자르면 measure.py가 **거부**한다(rc=2) — 경고로 넘어가지 않는다.

계기(2026-12-20 실사고): 주간 회차 프롬프트의 `measure.py --limit 900`이 모집단 1142건을
잘라 지난주 살아있던 서버 73건이 measured.json(매 회차 처음부터 다시 쓴다)에서 빠졌고,
회차 중간에 상한을 1500으로 올려 전수를 다시 재느라 3시간 상한(rc=124)에 걸려 죽었다.
모집단은 한 주에 832→1142로 늘었다 — 숫자 상한은 언젠가 다시 자른다. 그래서
기본=전수, 작은 상한은 거부, 디버그는 `--allow-truncate`를 명시해야 한다.

네트워크 금지 — 측정 함수는 부르면 실패하게 바꾼다.
실행: /data/ops/test-queue.sh --label mcpidx-limit -- python3 -m pytest tests/test_measure_limit_population.py -q
"""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import measure  # noqa: E402


def test_verdict_rules():
    assert measure.limit_verdict(1142, 0)[0] is True          # 기본 = 전수
    assert measure.limit_verdict(1142, 1142)[0] is True
    assert measure.limit_verdict(1142, 1500)[0] is True
    ok, msg = measure.limit_verdict(1142, 900)
    assert ok is False and "거부" in msg and "242" in msg      # 실사고 값 그대로
    ok, msg = measure.limit_verdict(1142, 900, allow_truncate=True)
    assert ok is True and "부분본" in msg


@pytest.fixture
def env(tmp_path, monkeypatch):
    items = [{"name": f"s{i}", "verdict": "keep", "sources": ["t"], "remotes": [],
              "packages": []} for i in range(5)]
    (tmp_path / "candidates_filtered.json").write_text(json.dumps({"items": items}))
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(measure.population, "load_classification", lambda: {})
    monkeypatch.setattr(measure.population, "measurable", lambda src, cls, b: list(src))

    def boom(*a, **k):
        raise AssertionError("원격 측정이 불리면 안 된다")
    monkeypatch.setattr(measure, "measure_remote", boom)
    monkeypatch.setattr(measure, "measure_package", boom)
    return tmp_path


def _run(monkeypatch, *argv):
    monkeypatch.setattr(sys, "argv", ["measure.py", *argv])
    return measure.main()


def test_small_limit_refused_without_writing(env, monkeypatch, capsys):
    assert _run(monkeypatch, "--limit", "3") == 2
    assert not (env / "measured.json").exists()
    assert "거부" in capsys.readouterr().err


def test_dry_run_touches_nothing(env, monkeypatch, capsys):
    assert _run(monkeypatch, "--dry-run") == 0
    assert not (env / "measured.json").exists()
    assert "통과 — 모집단 5건 전수" in capsys.readouterr().out
    assert _run(monkeypatch, "--dry-run", "--limit", "3") == 2


def test_cron_prompt_has_no_hardcoded_limit():
    """정규 회차 프롬프트에 숫자 상한을 다시 박지 마라 — 박으면 모집단이 그 숫자를 넘는 주에 또 자른다."""
    prompt = Path("/data/ops/mcp-index-prompt.md")
    if not prompt.exists():
        pytest.skip("ops 프롬프트가 없는 환경(공개 저장소 복제본)")
    import re
    assert not re.search(r"measure\.py[^\n]*--limit\s+\d", prompt.read_text(encoding="utf-8"))
