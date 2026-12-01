#!/usr/bin/env python3
"""분야별 채점(grades/) → 순위(ranking.json) 재산출 (2026-08-19).

**왜 다시 쓰나**: 종전 순위는 `tools/list` 지표만 보고 매긴 블라인드 심사였다. 실제로
물어보니 그 순위가 틀렸다 — 도구 125종으로 "도구 최다 1위"였던 서버가 키 없이 부르자 법령
도구 전체가 사용자 키를 요구해(BYOK 설계 — 2026-10-12 정정, 고장이 아니다) 사실을 한 줄도 못 줬고, 부동산 2위는 실거래가 대신 산식 미공개 매매
신호를 답으로 냈다. **작동을 안 보고 매긴 순위는 순위가 아니다.**

이제 순위는 채점자의 `권장순위`를 그대로 쓴다. 우리가 가중치를 새로 만들지 않는다 —
가중치를 우리가 정하는 순간 우리가 상위권인 표에서 그 설계를 반박할 방법이 없어진다.
채점자는 분야마다 하나이고, 기준·근거·사실오류를 전부 공개한다(JUDGING.md).

`why`는 채점자의 총평을 **자르지 않고** 담는다. 자르는 일은 표를 그리는 쪽(render)이
문장 경계에서 한다 — 여기서 잘라 두면 원자료(`ranking.json`)를 읽는 사람도 잘린 것만 본다.
사실오류는 건수를 따로 싣고 인용 전문은 `grades/`에 있다.

**분야가 틀린 서버는 순위에서 뺀다**(2026-08-19, `observed.py`). 뉴스 서버에게 상품
질문을 던지고 못 답했다고 순위를 내리는 것은 그 서버를 잰 것이 아니라 우리 수집기의
오분류를 그 서버 탓으로 돌린 것이다. 뺀 것은 감추지 않고 `분야교정`에 남겨 README가
「분야 교정」 구역으로 싣는다.
"""
import json
import pathlib

from observed import MISFILED


def main() -> int:
    items = {}
    for f in sorted(pathlib.Path("grades").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if "servers" not in d:
            continue
        cat = d["category"]
        by = {s["server"]: s for s in d["servers"]}
        top, moved = [], []
        for name in d.get("권장순위") or []:
            s = by.get(name)
            if not s:
                continue
            if name in MISFILED:
                moved.append({"name": name, "실제분야": MISFILED[name][1],
                              "근거": MISFILED[name][2]})
                continue
            rank = len(top) + 1
            errs = [e for q in s["questions"] for e in (q.get("사실오류") or [])]
            repro = s.get("재현성")
            # `why`는 **총평만** 담는다(2026-08-19 눈으로 읽고 고침). 종전엔 앞에
            # `사실오류 N건 — '<인용 60자>' · `를 붙였는데, 60자가 인용을 문장 중간에서
            # 자르고("이 데이터셋은  · ", "행정안전부( · ") 뒤이어 총평까지 잘려 두 번
            # 깨졌다. 사실오류는 이미 표에 **건수 열**로 나가고 인용 전문은 grades/에
            # 있으니, 순위 줄에서 잘린 인용을 또 보여 줄 이유가 없다.
            why = s.get("총평", "")
            # **이번 회차에 다시 묻지 않은 서버의 등수는 그렇다고 적는다**(2026-11-19, codex 교차검증).
            # 채점자가 권장순위에 올렸어도 점수·문장이 지난 회차 기록이면, 이번 회차에 함께 물어 본
            # 서버들과 같은 값으로 읽히게 두면 안 된다. `이번회차` 표지를 순위 줄 머리에 붙이고
            # 원문은 `이월`에 그대로 싣는다(grades/ 문장은 고치지 않는다).
            carried = s.get("이번회차") if "다시 묻지 않았다" in (s.get("이번회차") or "") else None
            if carried:
                why = (f"〔{carried.split(' — ')[0]} — 점수·문장은 지난 채점 회차 기록 그대로다〕 "
                       + why)
            top.append({"name": name, "rank": rank, "why": why,
                        "사실오류": len(errs), "재현성": repro,
                        "점수": [{k: q.get(k) for k in ("q", "정확성", "근거성", "완결성")}
                                for q in s["questions"]]})
            if carried:
                top[-1]["이월"] = carried
        if not top:
            continue
        # **몇 번 물었는지를 순위와 함께 싣는다**(2026-08-19, D-2026W34-26). 1회짜리
        # 순위는 서버의 성질과 모델의 주사위를 구별하지 못한다 — 우리 서버 반복측정에서
        # 4개 질문 자리 중 2곳이 등급이 갈렸다(variance/). 회차수를 안 적으면 독자는
        # 그 순위가 한 번의 주사위인지 세 번의 합의인지 알 방법이 없다.
        items[f"graded:{cat}"] = {
            # `top`은 **채점받은 전원**의 등수 레코드다(2026-10-11). 종전 `top[:3]`은 4위 이하를
            # 이름만 `전체순위`에 남겨, 렌더러가 그들을 "답변 품질을 채점하지 않았다"로 게시했다
            # — 잰 것을 안 쟀다고 공시한 결함. "상위 3개 먼저"는 렌더러의 노출 설계다.
            "category": cat, "top": top, "전체순위": [t["name"] for t in top],
            "분야교정": moved, "회차수": int(d.get("회차수") or 1),
            "note": d.get("분야_총평", ""), "candidates": len(d["servers"]),
            "by": "opus(실제 질문·답변 채점)", "순위_근거": d.get("순위_근거", "")}
        # 이월 등수가 있으면 채점자의 `순위_근거`는 그 서버를 순위표 밖에 둔 채 쓴 문장이다
        # ('맨 아래' 같은 서술이 지금 등수와 어긋난다). 채점 문장은 고치지 않고 곁에 적는다.
        carried_names = [t["name"] for t in top if t.get("이월")]
        # 2026-12-01 회차부터는 순위 채점자가 이월 서버의 지난 기록을 함께 받아 그들을 포함해
        # 줄 세웠다(`이월포함_순위`) — 그때 이 주석('순위표 밖에 둔 채 썼다')은 거짓이 되므로 싣지 않는다.
        if carried_names and not d.get("이월포함_순위"):
            items[f"graded:{cat}"]["순위_근거_주"] = (
                f"{'·'.join(carried_names)}는 이번 회차에 다시 묻지 않은 지난 회차 기록으로 순위에 "
                "있다 — 채점자는 이 서버를 순위표 밖에 둔 채 `순위_근거`를 썼으므로, 그 문장의 "
                "'맨 아래' 같은 순서 서술은 이 서버를 뺀 순서 기준이다(PROTOCOL 2026-11-19).")

    json.dump({"note": "분야별 순위. 근거는 실제 질문에 대한 답변을 Opus가 채점한 결과이며, "
                       "질문·호출기록·답변·채점이 answers/·grades/에 전부 있다. "
                       "기준 전문은 JUDGING.md. 우리가 가중치를 새로 만들지 않는다 — "
                       "채점자의 권장순위를 그대로 쓴다.",
               "model": "claude-opus (채점) / claude-haiku (답변 생성)",
               "items": items},
              open("ranking.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"ranking.json 재산출 — 분야 {len(items)}개")
    for v in items.values():
        errs = sum(t["사실오류"] for t in v["top"][:3])
        print(f"  {v['category']:<14} {' › '.join(t['name'].split('/')[-1][:20] for t in v['top'][:3])}"
              f"   (상위3 사실오류 {errs}건"
              + (f" · 분야교정 {len(v['분야교정'])}건 제외" if v["분야교정"] else "") + ")")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
