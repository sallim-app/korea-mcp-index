#!/usr/bin/env python3
"""채점 뒤 도구 목록이 바뀐 서버를 순위 줄에서 공시한다 (2026-12-20).

**왜 있나.** 순위 줄의 설명 문장은 채점 회차(매월 첫 화요일)에 나온 것이고, 가동·도구는
매주 다시 잰다. 그 사이 운영사가 도구를 없애면 문장은 없어진 기능을 광고한 채 다음 채점까지
간다 — 실사고 2026-12-19: io.boim/vendors가 12-16에 입찰·조달 도구를 종료해 6→5개가 됐는데
15위 문장은 11-03 채점 기록이라 "공공 입찰공고를 찾는 서버"로 남아 있었다.

**문장은 고치지 않는다.** 옛 채점에 새 설명을 붙이면 그건 채점이 아니라 우리 해설이다.
대신 그 문장이 **언제의 기록이고 그 뒤 무엇이 바뀌었는지**를 사실로 붙인다.

**비교 근거는 파일로 정한다**(결정적).
- 그 문장을 만든 회차 = `rounds/<회차>/targets.tsv`(둘째 열 = 서버 이름)에 그 서버가 있는
  가장 늦은 회차(그 회차 `noresp.json`에 있으면 — 응답 없어 채점 못 함 — 그 회차는 건너뛴다).
  어디에도 없으면 회차를 모르는 것이다.
- 그 회차 당시 도구 = 그 회차 커밋(= `rounds/<회차>/targets.tsv`를 처음 넣은 커밋)의
  `measured.json`. `remote.tool_names`가 있으면 이름 집합으로, 없으면(2026-12-20 이전 측정은
  개수만 남겼다) 개수로만 비교한다.
- 지금 도구 = 지금 `measured.json`의 `remote.tool_names`, 없으면 `schemas/tools.json`의 이름.

**못 비교한 것은 숨기지 않고 센다.** 회차를 모르거나, 그 회차 도구 기록이 없거나, 지금 도구
값이 없거나, 이름 기록이 없는데 개수가 같으면(같은지 다른지 모른다) 공시하지 않고
"비교 기록 없음"으로 세어 렌더 로그에 총계를 찍는다. 못 봄 ≠ 같음이다.

`python3 tool_drift.py`는 공시 대상 목록을 찍는다 — 월간 채점 회차가 "도구 목록이 달라진
서버"를 고를 때 쓰는 값이다(웹판 index.json `tools_changed_since_grade`와 같은 계산).
"""
from __future__ import annotations

import csv
import functools
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent

# 비교 기록 없음 사유 — 렌더 로그와 테스트가 같은 말을 쓴다.
NO_ROUND = "채점 회차 기록 없음"
NO_THEN = "채점 당시 도구 기록 없음"
NO_NOW = "지금 도구 값 없음"
NAMES_UNKNOWN = "이름 기록 없음(개수 같음)"


def round_index(rounds_dir: pathlib.Path) -> dict[str, str]:
    """서버 이름 → 그 서버를 마지막으로 채점한 회차(디렉터리 이름 = 날짜)."""
    out: dict[str, str] = {}
    for d in sorted(p for p in pathlib.Path(rounds_dir).iterdir() if p.is_dir()):
        t = d / "targets.tsv"
        if not t.exists():
            continue
        # 대상이었어도 응답하지 않아 채점하지 못한 서버는 그 회차 문장이 없다(옛 문장이 남는다).
        try:
            noresp = set(json.loads((d / "noresp.json").read_text(encoding="utf-8")))
        except (OSError, ValueError):
            noresp = set()
        with t.open(encoding="utf-8") as f:
            for row in csv.reader(f, delimiter="\t"):
                if len(row) >= 2 and row[1].strip() and row[1].strip() not in noresp:
                    out[row[1].strip()] = d.name      # 정렬 순회라 늦은 회차가 덮는다
    return out


def _tools_of(rec: dict | None) -> dict:
    rm = (rec or {}).get("remote") or {}
    names = rm.get("tool_names")
    return {"names": set(names) if isinstance(names, list) else None,
            "count": rm.get("tool_count")}


@functools.lru_cache(maxsize=None)
def git_round_snapshot(round_date: str, repo: str = str(ROOT)) -> dict[str, dict] | None:
    """그 회차 커밋의 measured.json → 서버별 {names, count}. 커밋을 못 찾으면 None."""
    def git(*a):
        return subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True)
    r = git("log", "--diff-filter=A", "--format=%H", "--", f"rounds/{round_date}/targets.tsv")
    commits = r.stdout.split()
    if r.returncode or not commits:
        return None
    s = git("show", f"{commits[-1]}:measured.json")
    if s.returncode:
        return None
    try:
        items = json.loads(s.stdout)["items"]
    except (ValueError, KeyError):
        return None
    return {i["name"]: _tools_of(i) for i in items}


def current_tools(measured_items: list, specs: dict | None) -> dict[str, dict]:
    out = {}
    for i in measured_items:
        t = _tools_of(i)
        if t["names"] is None and specs and i["name"] in specs:
            t["names"] = {s.get("name") for s in specs[i["name"]] if s.get("name")}
        out[i["name"]] = t
    return out


def load_specs(path: pathlib.Path = ROOT / "schemas" / "tools.json") -> dict | None:
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))["items"]
    except (OSError, ValueError, KeyError):
        return None


def compute(ranked: list[str], measured_items: list, *, specs: dict | None = None,
            rounds_dir: pathlib.Path = ROOT / "rounds", snapshot=git_round_snapshot,
            renamed: dict[str, str] | None = None) -> tuple[dict, dict]:
    """ranked(채점받은 서버 이름, grades/ 표기) → (drift, no_record).

    drift: 이름 → {graded, then, now, removed, added, names_known}. 개명한 서버는 지금 이름으로도 싣는다.
    no_record: 이름 → 사유(위 상수 넷 중 하나).
    """
    rounds = round_index(rounds_dir)
    now_all = current_tools(measured_items, specs)
    now_of = {old: new for new, old in (renamed or {}).items()}
    drift, no_record = {}, {}
    for name in dict.fromkeys(ranked):
        cur_name = now_of.get(name, name)
        # targets.tsv 둘째 열은 측정 이름(개명 뒤 이름)이라 두 이름으로 다 찾는다.
        r = rounds.get(name) or rounds.get(cur_name)
        if not r:
            no_record[name] = NO_ROUND
            continue
        snap = snapshot(r) or {}
        then = snap.get(name) or snap.get(cur_name)
        if not then or then["count"] is None:
            no_record[name] = NO_THEN
            continue
        now = now_all.get(cur_name) or now_all.get(name)
        if not now or now["count"] is None:
            no_record[name] = NO_NOW
            continue
        if then["names"] is not None and now["names"] is not None:
            if then["names"] == now["names"]:
                continue
            info = {"graded": r, "then": then["count"], "now": now["count"],
                    "removed": sorted(then["names"] - now["names"]),
                    "added": sorted(now["names"] - then["names"]), "names_known": True}
        elif then["count"] != now["count"]:
            info = {"graded": r, "then": then["count"], "now": now["count"],
                    "removed": None, "added": None, "names_known": False}
        else:
            no_record[name] = NAMES_UNKNOWN
            continue
        drift[name] = info
        if cur_name != name:
            drift[cur_name] = info
    return drift, no_record


def change_text(info: dict) -> str:
    """'그 뒤 도구 목록이 바뀌었다(…)' — 괄호 안은 기록에 있는 것만."""
    head = f"{info['then']}→{info['now']}"
    if info["names_known"]:
        bits = [head]
        if info["removed"]:
            bits.append("빠짐: " + ", ".join(info["removed"]))
        if info["added"]:
            bits.append("생김: " + ", ".join(info["added"]))
        return f"그 뒤 도구 목록이 바뀌었다({' · '.join(bits)})"
    return f"그 뒤 도구 수가 바뀌었다({head}, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다)"


def split_why(why: str, info: dict | None) -> tuple[str, str]:
    """순위 줄 이유 → (머리 표지, 본문). 표지는 자르면 안 되고 본문만 자른다.

    공시가 없으면 머리는 빈 문자열이고 본문은 원래 문장 그대로다(기존 렌더와 같다).
    〔다시 묻지 않았다〕 표지가 있으면 그 안에 이어 쓴다 — 표지 두 개를 나란히 두지 않는다.
    """
    if not info:
        return "", why
    tail = f"{change_text(info)}. 다음 채점 회차에서 다시 묻는다〕"
    if why.startswith("〔") and "〕" in why:
        i = why.index("〕")
        return why[:i] + f"({info['graded']} 채점). " + tail, why[i + 1:].strip()
    return f"〔이 문장은 {info['graded']} 채점 기록이다 — " + tail, why.strip()


def render_why(why: str, info: dict | None, n: int, clip) -> str:
    head, body = split_why(why, info)
    if not head:
        return clip(why, n)
    return head + " " + clip(body, max(n - len(head), 80))


def summary(no_record: dict) -> str:
    from collections import Counter
    c = Counter(no_record.values())
    return (f"비교 기록 없음 {len(no_record)}건"
            + (" (" + " · ".join(f"{k} {v}" for k, v in c.most_common()) + ")" if c else ""))


def from_files(root: pathlib.Path = ROOT) -> tuple[dict, dict]:
    """저장소 파일만으로 계산한다 — 렌더 두 개와 CLI가 같은 길을 탄다."""
    from observed import RENAMED
    rk = json.loads((root / "ranking.json").read_text(encoding="utf-8"))["items"]
    ranked = [t["name"] for v in rk.values() for t in v["top"]]
    items = json.loads((root / "measured.json").read_text(encoding="utf-8"))["items"]
    return compute(ranked, items, specs=load_specs(root / "schemas" / "tools.json"),
                   rounds_dir=root / "rounds", renamed=RENAMED)


def main() -> int:
    drift, no_record = from_files()
    seen = set()
    for name, info in sorted(drift.items()):
        if id(info) in seen:
            continue
        seen.add(id(info))
        print(f"{name}\t{info['graded']}\t{change_text(info)}")
    print(f"채점 뒤 도구 목록 바뀜 {len(seen)}건 · {summary(no_record)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
