"""남의 서버 응답을 공개 저장소에 옮겨 적기 전에 개인정보 패턴을 가린다 — 단일 정본.

LICENSE는 `answers/`·`probes/`의 발췌가 "개인정보 패턴을 가린다"고 약속한다. 종전엔 이
함수가 probe_quality.py 안에만 있었고, `answers/`를 만드는 회차 조립 스크립트
(rounds/*/assemble.py)는 답변 원문을 그대로 썼다 — 그래서 2026-12-01 회차의
answers/golftop-booking.md에 '실명 010-xxxx-xxxx'가 5줄(2명) 그대로 실렸다(2026-12-11 야간 감사).
이제 둘 다 여기를 부른다. 새 회차의 assemble도 `privacy.mask()`를 거쳐 써야 한다
(회귀 tests/test_privacy_mask.py가 answers/ 전체와 assemble 경로를 함께 본다).

**숫자 경계를 둔다.** 종전 정규식은 경계가 없어 시가총액·타임스탬프 같은 긴 숫자 한가운데의
'019…'·'010…'를 전화번호로 잘라 먹었다(answers/stock-data-mcp.md의 MKTCAP 142019702931000이
그 꼴). 주민번호는 하이픈이 없을 때 앞 6자리가 실제 날짜(YYMMDD)일 때만 가린다 — 13자리
금액·밀리초 타임스탬프를 개인정보로 오인하지 않기 위해서다.
"""
from __future__ import annotations

import re

PHONE = re.compile(r"(?<!\d)01[016-9][- .]?\d{3,4}[- .]?\d{4}(?!\d)")
RRN = re.compile(r"(?<!\d)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])-?[1-4]\d{6}(?!\d)")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")

MASK = [(PHONE, "[전화]"), (RRN, "[주민번호]"), (EMAIL, "[이메일]")]


def mask(t: str) -> str:
    for rx, rep in MASK:
        t = rx.sub(rep, t)
    return t


if __name__ == "__main__":   # 기존 파일 일괄 적용: python3 privacy.py <파일…>
    import pathlib
    import sys
    for p in map(pathlib.Path, sys.argv[1:]):
        s = p.read_text(encoding="utf-8")
        m = mask(s)
        if m != s:
            p.write_text(m, encoding="utf-8")
            print("masked", p)
