#!/usr/bin/env python3
"""GitHub 토큰이 만료돼 401이면 후보·보강 파일을 덮어쓰지 않고 rc=3으로 멈춘다.

계기(2026-11-22 실측): 만료 토큰으로 collect가 82개 질의 전부 401을 notes에만 남기고
candidates_raw.json을 덮어썼고(keep 458→255), enrich도 401을 삼켜 357건 전부 0/0인 채
candidates_enriched.json을 덮어썼다 — 둘 다 rc=0. 지난주에도 같았다. 못 본 것이 '없음'으로
굳어 measure 단계가 남의 서버를 잘못 공시하게 된다. 일시 실패(403/429·네트워크)는 종전대로.

네트워크 금지 — urllib을 전부 가짜로 바꾼다.
실행: /data/ops/test-queue.sh --label mcpidx-authfix -- python3 -m pytest tests/test_github_auth_fail_closed.py -q
"""
import io
import json
import sys
import urllib.error
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import collect_candidates as cc  # noqa: E402
import enrich as en  # noqa: E402


def _raiser(code):
    def fake(req, timeout=None):
        raise urllib.error.HTTPError(getattr(req, "full_url", "u"), code, "x", {}, io.BytesIO(b""))
    return fake


@pytest.fixture
def collect_env(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(cc.time, "sleep", lambda *_: None)
    monkeypatch.setattr(cc, "queries", lambda: [("a", "기타"), ("b", "기타")])
    monkeypatch.setattr(cc, "from_registry", lambda: ({}, []))
    monkeypatch.setattr(cc, "from_mcpmoa", lambda: ({}, []))
    monkeypatch.setattr(cc, "from_tips", lambda *a, **k: ({}, []))
    monkeypatch.setattr(cc.tokens, "token", lambda key="GITHUB_TOKEN": "tok")
    return tmp_path


def test_collect_401_aborts_without_writing(collect_env, monkeypatch, capsys):
    monkeypatch.setattr(cc.urllib.request, "urlopen", _raiser(401))
    with pytest.raises(SystemExit) as ei:
        sys.exit(cc.main())
    assert ei.value.code == 3
    assert not (collect_env / "candidates_raw.json").exists()
    assert "401" in capsys.readouterr().err


def test_collect_401_without_token_also_aborts(collect_env, monkeypatch):
    monkeypatch.setattr(cc.tokens, "token", lambda key="GITHUB_TOKEN": None)
    monkeypatch.setattr(cc.urllib.request, "urlopen", _raiser(401))
    with pytest.raises(SystemExit) as ei:
        sys.exit(cc.main())
    assert ei.value.code == 3
    assert not (collect_env / "candidates_raw.json").exists()


def test_from_github_rate_limit_stays_a_note(collect_env, monkeypatch):
    monkeypatch.setattr(cc.urllib.request, "urlopen", _raiser(429))
    found, notes = cc.from_github("tok")
    assert found == {} and len(notes) == 2 and "수집 실패" in notes[0]


@pytest.fixture
def enrich_env(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(en.time, "sleep", lambda *_: None)
    item = {"verdict": "keep", "repo_url": "https://github.com/o/r"}
    (tmp_path / "candidates_filtered.json").write_text(json.dumps({"items": [item]}), encoding="utf-8")
    return tmp_path


def test_enrich_401_aborts_without_writing(enrich_env, monkeypatch, capsys):
    monkeypatch.setattr(en, "github_token", lambda: "tok")
    monkeypatch.setattr(en.urllib.request, "urlopen", _raiser(401))
    with pytest.raises(SystemExit) as ei:
        sys.exit(en.main())
    assert ei.value.code == 3
    assert not (enrich_env / "candidates_enriched.json").exists()
    assert "401" in capsys.readouterr().err


def test_enrich_without_token_aborts_at_start(enrich_env, monkeypatch):
    monkeypatch.setattr(en, "github_token", lambda: None)
    called = []
    monkeypatch.setattr(en.urllib.request, "urlopen", lambda *a, **k: called.append(1))
    with pytest.raises(SystemExit) as ei:
        sys.exit(en.main())
    assert ei.value.code == 3 and not called
    assert not (enrich_env / "candidates_enriched.json").exists()


def test_enrich_api_transient_errors_stay_err_dicts(monkeypatch):
    monkeypatch.setattr(en.time, "sleep", lambda *_: None)
    monkeypatch.setattr(en.urllib.request, "urlopen", _raiser(404))
    assert en._api("/x", "tok") == {"_err": 404}


@pytest.mark.parametrize("flag", ["--measure-axes", "--repair-packages"])
def test_measure_axis_modes_401_stop_rc3_without_writing(tmp_path, monkeypatch, capsys, flag):
    """measure.py 두 축 재측정도 401이면 트레이스백이 아니라 rc=3, measured.json은 그대로
    (predeploy codex 2026-12-01: enrich 진입점만 401을 잡았다)."""
    import measure as ms
    monkeypatch.chdir(tmp_path)
    body = {"items": [{"name": "a/b", "repo_url": "https://github.com/a/b",
                       "package": {"type": "npm", "id": "-r"}}]}
    (tmp_path / "measured.json").write_text(json.dumps(body), encoding="utf-8")
    before = (tmp_path / "measured.json").read_text(encoding="utf-8")
    monkeypatch.setattr(en, "github_token", lambda: "tok")
    monkeypatch.setattr(en.urllib.request, "urlopen", _raiser(401))
    monkeypatch.setattr(ms.time, "sleep", lambda *_: None)
    monkeypatch.setattr(sys, "argv", ["measure.py", flag])
    assert ms.main() == 3
    assert (tmp_path / "measured.json").read_text(encoding="utf-8") == before
    assert "401" in capsys.readouterr().err
