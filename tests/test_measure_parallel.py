"""측정 병렬화의 예의 불변식 (2026-12-21).

순차 측정(12-20 회차 1,142건 46분)을 호스트별 줄로 나눴다. 지켜야 하는 것 셋:
  ① 같은 호스트에 대한 호출은 겹치지 않는다 — 남의 서버 하나가 받는 부하는 종전과 같다
  ② 같은 호스트 안의 호출 사이 간격(PAUSE)도 그대로다
  ③ 전역 동시 수는 상한(workers) 안이다
  ④ 결과는 순차와 똑같다 — 순회 순서와 무관하게 입력 순서로 쓴다
가짜 클라이언트로 동시성을 직접 관측한다(남의 서버를 치지 않는다).
"""
import collections
import json
import pathlib
import sys
import threading
import time

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import measure  # noqa: E402


class Probe:
    """호스트별·전역 동시 실행 수와 호출 시각을 기록하는 가짜 클라이언트."""

    def __init__(self, group=lambda h: h, hold=0.02):
        self.lock = threading.Lock()
        self.active = collections.Counter()
        self.max_active = collections.Counter()
        self.glob = 0
        self.max_glob = 0
        self.spans = collections.defaultdict(list)   # 그룹 → [(시작, 끝)]
        self.group = group
        self.hold = hold

    def hit(self, url, result):
        g = self.group(measure.host_of(url))
        with self.lock:
            self.active[g] += 1
            self.glob += 1
            self.max_active[g] = max(self.max_active[g], self.active[g])
            self.max_glob = max(self.max_glob, self.glob)
            t0 = time.monotonic()
        time.sleep(self.hold)
        with self.lock:
            self.active[g] -= 1
            self.glob -= 1
            self.spans[g].append((t0, time.monotonic()))
        return result


def _fake_remote(url):
    # 결과는 주소로만 정해진다 — 언제 어느 줄에서 쟀든 같은 값.
    n = sum(map(ord, url))
    live = n % 3 != 0
    out = {"url": url, "http": 200 if live else None, "cold_ms": n % 97, "latency_ms": n % 97,
           "retried": False, "transports_tried": ["streamable-http"],
           "transport": "streamable-http" if live else None,
           "status": "live" if live else "unverified",
           "status_label": "살아있음 확인" if live else "확인 못 함", "reachable": live,
           "why": ""}
    if live:
        out.update(needs_key=False, tool_count=n % 11, tool_names=[f"t{n % 5}"])
    return out


def _fixture():
    """호스트 6곳(한 곳에 10건 몰림)·패키지 npm/pypi·제3자 주소·주소도 패키지도 없는 것·
    README 공유 주소(2차 그물)를 섞는다."""
    items = []
    hosts = ["big.example"] * 10 + ["a.example", "b.example", "c.example", "d.example",
                                    "e.example"] * 2
    for i, h in enumerate(hosts):
        it = {"name": f"s{i:02d}", "repo_url": f"https://github.com/o/s{i}", "stars": i,
              "pushed": "2026-12-01", "archived": False, "sources": ["registry"],
              "remotes": [{"url": f"https://{h}/mcp/{i}"}]}
        if i % 4 == 0:
            it["packages"] = [{"type": "npm" if i % 8 == 0 else "pypi", "id": f"pkg-s{i}"}]
        items.append(it)
    items.append({"name": "third", "repo_url": "", "sources": ["github"],
                  "remotes": [{"url": "https://glama.ai/mcp/x", "confidence": "readme"}]})
    items.append({"name": "nothing", "repo_url": "", "sources": ["github"], "remotes": []})
    for k in range(2):
        items.append({"name": f"dup{k}", "repo_url": "", "sources": ["github"],
                      "remotes": [{"url": "https://shared.example/mcp", "confidence": "readme"}]})
    return items


@pytest.fixture
def fake(monkeypatch):
    probe = Probe()
    monkeypatch.setattr(measure, "PAUSE", 0.03)
    monkeypatch.setattr(measure, "measure_remote", lambda u: probe.hit(u, _fake_remote(u)))
    monkeypatch.setattr(measure, "measure_paid_disclosure",
                        lambda u: probe.hit(u, {"disclosed": False}))
    monkeypatch.setattr(measure, "measure_package",
                        lambda p: probe.hit(f"https://{measure.REGISTRY_HOSTS[p['type']]}/",
                                            {"type": p["type"], "id": p["id"],
                                             "installable": True}))
    return probe


def test_same_host_never_overlaps_and_global_cap(fake):
    measure.measure_population(_fixture(), workers=4, progress=False)
    assert fake.max_active and max(fake.max_active.values()) == 1, dict(fake.max_active)
    assert fake.max_glob <= 4
    assert fake.max_glob > 1, "병렬이 실제로 일어나지 않았다 — 측정 속도 개선이 죽은 코드"


def test_pause_kept_between_calls_on_same_host(fake):
    measure.measure_population(_fixture(), workers=4, progress=False)
    spans = sorted(fake.spans["big.example"])
    # big.example 한 서버 = 원격(+유료공시) 뒤 PAUSE. 다음 서버의 첫 호출은 그 뒤에야 온다.
    assert len(spans) >= 10
    # 서버 단위로 묶어 보기: 원격·공시가 붙어 오고 그다음 서버까지는 PAUSE 이상 빈다.
    gaps = [b[0] - a[1] for a, b in zip(spans, spans[1:])]
    big_gaps = [g for g in gaps if g >= measure.PAUSE * 0.9]
    assert len(big_gaps) >= 9, gaps


def test_parallel_result_identical_to_serial(fake):
    items = _fixture()
    serial = measure.measure_population(items, workers=1, progress=False)
    par = measure.measure_population(items, workers=8, progress=False)
    assert json.dumps(serial, ensure_ascii=False) == json.dumps(par, ensure_ascii=False)
    out, notes = par
    # 구조는 종전 순차 루프 그대로 — 입력 순서·키 순서·노트 순서.
    assert [r["name"] for r in out] == [i["name"] for i in items]
    live = next(r for r in out if (r["remote"] or {}).get("reachable"))
    assert list(live)[:9] == ["name", "repo_url", "stars", "pushed", "archived", "sources",
                              "remote", "paid_disclosure", "package"]
    assert live["remote"]["url_source"] == "registry"
    assert notes[0].startswith("third: ") and notes[1].startswith("nothing: ")


def test_redirect_aliases_share_one_lane(monkeypatch):
    """지난 회차에 A→B로 옮겨 간 주소는 B와 같은 줄 — B가 동시에 두 번 맞지 않는다."""
    prev = [{"remote": {"redirected_from": "https://old.example/mcp", "url": "https://new.example/mcp"}}]
    alias = measure.host_aliases(prev)
    assert alias["old.example"] == alias["new.example"]
    probe = Probe(group=lambda h: alias.get(h, h))
    monkeypatch.setattr(measure, "PAUSE", 0)
    monkeypatch.setattr(measure, "measure_remote", lambda u: probe.hit(u, _fake_remote(u)))
    monkeypatch.setattr(measure, "measure_paid_disclosure", lambda u: {"disclosed": False})
    items = [{"name": f"r{i}", "repo_url": "", "sources": [],
              "remotes": [{"url": f"https://{'old' if i % 2 else 'new'}.example/mcp/{i}"}]}
             for i in range(8)]
    measure.measure_population(items, workers=8, prev_items=prev, progress=False)
    assert probe.max_active[alias["new.example"]] == 1


def test_registry_gate_holds_across_lanes(monkeypatch):
    """--repair-packages는 GitHub 줄 안에서도 레지스트리를 친다 — 자물쇠가 레지스트리를 한 번에
    하나로 묶는지 실제 measure_package로 본다."""
    probe = Probe(hold=0.02)

    class _Resp:
        def __init__(self, body):
            self.b = body

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self, *a):
            return self.b

    def fake_urlopen(req, timeout=None):
        return probe.hit(req.full_url, _Resp(b'{"dist-tags": {"latest": "1.0"}, "time": {}}'))

    monkeypatch.setattr(measure.urllib.request, "urlopen", fake_urlopen)
    tasks = [(f"lane{i % 4}", (lambda i=i: measure.measure_package({"type": "npm", "id": f"p{i}"})))
             for i in range(12)]
    res = measure.run_lanes(tasks, workers=4)
    assert all(r["installable"] is True for r in res)
    assert probe.max_active["registry.npmjs.org"] == 1


def test_lane_error_propagates_and_stops(monkeypatch):
    started = []

    def boom():
        raise RuntimeError("401")

    def ok(i):
        started.append(i)
        time.sleep(0.01)
        return i

    tasks = [("x", boom)] + [("x", (lambda i=i: ok(i))) for i in range(5)]
    with pytest.raises(RuntimeError):
        measure.run_lanes(tasks, workers=3)
    assert started == [], "같은 줄의 뒤 일은 예외 뒤에 시작하지 않는다"


def test_repair_packages_parallel_equals_serial(tmp_path, monkeypatch):
    import enrich
    body = {"items": [{"name": f"n{i}", "repo_url": f"https://github.com/o/pkg{i}",
                       "package": {"type": "npm" if i % 2 else "pypi", "id": f"pkg{i}"}}
                      for i in range(10)]}
    monkeypatch.setattr(enrich, "github_token", lambda: None)
    monkeypatch.setattr(measure.time, "sleep", lambda *_: None)
    monkeypatch.setattr(measure, "measure_package",
                        lambda p: {"type": p["type"], "id": p["id"], "installable": True,
                                   "version": "1"})
    monkeypatch.chdir(tmp_path)
    outs = []
    for w in (1, 4):
        (tmp_path / "measured.json").write_text(json.dumps(body), encoding="utf-8")
        assert measure.repair_packages(w) == 0
        outs.append((tmp_path / "measured.json").read_text(encoding="utf-8"))
    assert outs[0] == outs[1]
