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

**연락처 문맥의 성명도 가린다(2026-12-11 · T-2026W50-64).** 번호만 가리고 '담당 매니저 전화 —
홍길동 [전화]'처럼 실명을 남기면 여전히 특정 개인의 연락 창구가 공개된다. 가리는 범위는
좁다 — 전화·이메일(가린 뒤의 자리표시 포함) **바로 앞뒤에 붙은** 한국 성씨로 시작하는 2~4자
한글 낱말(직함 '매니저'·'님' 등은 허용)만 `[성명]`으로 바꾼다. 연락처와 떨어진 이름(뉴스 제목의
공인 이름 등)은 건드리지 않고, '고객센터'·'문의'·'대표' 같은 일반 명사는 제외어로 거른다.
역 이름은 앞말이 제외어(지명)일 때만 지킨다('강남역'은 두고 '김민역'은 가린다 — '역'을 통째로
접미사 예외로 두면 '역'으로 끝나는 실명이 샌다). 제외어에 없는 장소명이 연락처 옆에 오면 `[성명]`으로 가려질 수 있다 — 과잉 마스킹은
공개 쪽으로 새지 않는 방향이라 감수한다(실명을 놓치는 쪽보다 낫다).
"""
from __future__ import annotations

import re

PHONE = re.compile(r"(?<!\d)01[016-9][- .]?\d{3,4}[- .]?\d{4}(?!\d)")
RRN = re.compile(r"(?<!\d)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])-?[1-4]\d{6}(?!\d)")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")

MASK = [(PHONE, "[전화]"), (RRN, "[주민번호]"), (EMAIL, "[이메일]")]

# 성명 후보: 흔한 한국 성씨(단성·복성) + 이름 1~3자, 앞뒤가 한글이 아닐 것
SURNAMES = ("남궁|황보|제갈|선우|독고|사공|서문|"
            "김|이|박|최|정|강|조|윤|장|임|한|오|서|신|권|황|안|송|류|유|전|홍|고|문|양|손|배|백|허|"
            "남|심|노|하|곽|성|차|주|우|구|민|나|진|지|엄|채|원|천|방|공|현|함|변|염|여|추|도|소|"
            "석|선|설|마|길|연|위|표|명|기|반|라|왕|금|옥|육|인|맹|제|모|탁|국|어|은|편|용|예|경|봉|"
            "사|부|가|복|태|목|형|피|두|감|음|빈|동|온|호|범|좌|팽|승|간|상|갈|단|견|당|화|창|옹|순")
_NAME = rf"(?<![가-힣])(?:{SURNAMES})[가-힣]{{1,3}}?"
_TITLE = r"(?:[ \t]*(?:님|씨|매니저|팀장|과장|대리|실장|부장|차장|주임|사원|대표|원장|점장|프로|코치|담당자?))?"
_CONTACT = r"(?:\[전화\]|\[이메일\])"
_SEP = r"[ \t*_]*(?:[:：(/,\-–—][ \t*_]*)?"   # 같은 줄 안의 공백·마크다운 강조(**, _)·구분 기호 — 줄바꿈은 넘지 않는다
# 이름 줄 바로 다음 줄이 (전화·연락처 같은 표지 뒤) 연락처로 시작하면 그 줄바꿈 하나만 넘는다
_SEP_NL = (r"(?:" + _SEP + r"|[ \t*_]*\n[ \t*_]*(?:[-•·>][ \t*_]*)*"
           r"(?:(?:전화번호|전화|연락처|휴대폰|핸드폰|이메일|메일|HP|Tel|TEL|E-?mail)[ \t]*+(?:[:：][ \t]*+)?)?)")
# ↑ 표지 뒤 공백은 소유 수량자로 한 번만 먹는다 — 종전 `[ \t]*[:：]?[ \t]*`는 콜론이 없을 때 두 반복이
#   공백을 나눠 갖는 경우를 전부 시도해 긴 공백에서 제곱 시간이 났다(predeploy codex 61b14096 :45)
# 이름 뒤에 호칭이 붙어 써도(`홍길동매니저`) 잡도록 이름은 비탐욕, 호칭 다음엔 한글이 오면 안 된다
NAME_BEFORE = re.compile(rf"({_NAME}){_TITLE}(?![가-힣])(?={_SEP_NL}{_CONTACT})")
NAME_AFTER = re.compile(rf"({_CONTACT}\)?{_SEP})({_NAME}){_TITLE}(?![가-힣])")
# 성씨로 시작하는 일반 명사 — 연락처 옆에 와도 사람 이름이 아니다
NOT_NAME = frozenset("""
고객센터 고객 문의 문의처 대표 대표번호 대표전화 전화 전화번호 연락 연락처 이메일 메일 번호 휴대폰 핸드폰
상담 상담원 상담실 예약 예약실 안내 안내처 접수 접수처 담당 담당자 매장 지점 본점 본사 사무실 사무국
센터 지원 지원팀 운영 운영팀 관리 관리자 관리실 주소 팩스 직통 내선 문자 카톡 공식 대리점 판매 판매처
영업 영업팀 지역 구역 권역 지사 정보 기타 또는 및 등 하기 아래 위 이하 이상 상기 주문 반품 교환 배송 고객님 회사 학교 병원
오전 오후 평일 주말 주중 야간 주간 휴일 당일 상시 긴급 본관 정문 현장 사무 업무 일반 개인 법인 단체 기업
서울 부산 인천 광주 대전 울산 세종 경기 강원 충북 충남 전북 전남 경북 경남 제주 수원 성남 용인 고양 안양
안산 남양주 천안 청주 전주 포항 창원 김해 김포 양산 구미 진주 원주 강릉 강남 강북 강서 강동 서초 송파 마포
종로 중구 노원 은평 성북 동작 관악 하남 시흥 화성 평택 오산 군포 의왕 과천 광명 구리 이천 여주 양평 파주
연천 포천 동두천 가평 남구 동구 서구 북구 수성 해운대 기장 유성 서귀포 제천 충주 공주 아산 서산 당진 논산
시청 구청 군청 도청 서울역 마감 가능 불가 완료 종료 진행 대기 확정 취소 변경 신청 결제 입금 환불 조회
확인 요청 회신 발송 수신 송신 상태 현재 기본 공통 목포 여수 순천 나주 경주 안동 영주 상주 문경 거제 통영 사천 밀양 춘천 속초 동해 삼척 태백 홍천 횡성
""".split())
_PLACE_SUFFIX = re.compile(r"(?:점|센터|본부|사무소|세무서|팀|시청|구청|군청|도청|교육청|경찰청)$")   # '강남점'·'서울역' 등 장소·조직(3자 이상만 — 2자 실명 보호)


# 조사는 **이름 끝 글자로 흔치 않은 것만** 뗀다 — '은·이·가·도·나·만'은 이름 끝 글자로 흔해서
# 떼면 '이상은'(→제외어 '이상')·'정보나' 같은 실명이 그대로 남는다(predeploy codex 61b14096 :71).
# 그 결과 '문의가 [전화]' 같은 꼴은 [성명]으로 가려질 수 있다 — 공개 쪽으로 새지 않는 방향이다.
_PARTICLE = re.compile(r"(?:으로|에서|는|을|를|로|에|의|와|과)$")


def _sub_name(m: re.Match, grp: int) -> str:
    name = m.group(grp)
    if (name in NOT_NAME or _PARTICLE.sub("", name) in NOT_NAME
            or (len(name) >= 3 and _PLACE_SUFFIX.search(name))
            or (len(name) >= 3 and name.endswith("역") and name[:-1] in NOT_NAME)):   # '강남역'·'부산역'
        return m.group(0)
    s, e = m.start(grp) - m.start(0), m.end(grp) - m.start(0)
    whole = m.group(0)
    return whole[:s] + "[성명]" + whole[e:]


def mask(t: str) -> str:
    for rx, rep in MASK:
        t = rx.sub(rep, t)
    t = NAME_BEFORE.sub(lambda m: _sub_name(m, 1), t)
    t = NAME_AFTER.sub(lambda m: _sub_name(m, 2), t)
    return t


# ── 발췌 길이 상한(2026-12-15) ──────────────────────────────────────────────
# LICENSE는 `answers/`·`probes/`의 응답 발췌를 "400~500자로 제한"한다고 약속한다. probes/는
# probe_quality.EXCERPT(500)로 잘려 왔지만 answers/를 만드는 회차 조립(rounds/*/assemble.py)은
# 답변자가 붙인 코드블록을 그대로 실어, 2026-12-15 실측 코드블록 783개 중 328개가 500자를 넘었다
# (최대 12,619자 answers/jaryo-korean-companies.md). LICENSE 문구가 아니라 산출물을 약속에 맞춘다.
EXCERPT_MAX = 500
CLIP_MARK = "…(이하 생략 — 발췌 500자 상한, 원문은 해당 MCP 호출)"
_FENCE = re.compile(r"^(\s*)(`{3,}|~{3,})")


def _clip_body(body: str, limit: int) -> str:
    if len(body) <= limit:
        return body
    keep = body[: max(0, limit - len(CLIP_MARK) - 1)].rstrip()
    return (keep + "\n" if keep else "") + CLIP_MARK


def clip_excerpts(t: str, limit: int = EXCERPT_MAX) -> str:
    """마크다운의 펜스 코드블록 본문을 `limit`자(표지 포함) 이하로 자른다. 멱등이다.

    본문 = 여는 펜스 줄과 닫는 펜스 줄 사이(끝 줄바꿈 제외). 닫히지 않은 펜스는 파일 끝까지를
    본문으로 본다 — 펜스 짝이 깨진 파일에서 긴 본문이 상한을 빠져나가지 않게."""
    lines = t.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        m = _FENCE.match(lines[i])
        if not m:
            out.append(lines[i]); i += 1; continue
        fence = m.group(2)
        out.append(lines[i])
        j = i + 1
        while j < len(lines):
            c = _FENCE.match(lines[j])
            if c and c.group(2)[0] == fence[0] and len(c.group(2)) >= len(fence) \
                    and lines[j].strip() == c.group(2):
                break
            j += 1
        body = "\n".join(lines[i + 1:j])
        if i + 1 < j:
            out.extend(_clip_body(body, limit).split("\n"))
        if j < len(lines):
            out.append(lines[j])
        i = j + 1
    return "\n".join(out)


def publishable(t: str) -> str:
    """공개 저장소에 옮겨 적기 전 처리 — 개인정보 가림 → 발췌 상한. answers/ 조립은 이것을 부른다."""
    return clip_excerpts(mask(t))


if __name__ == "__main__":   # 기존 파일 일괄 적용: python3 privacy.py <파일…>
    import pathlib
    import sys
    for p in map(pathlib.Path, sys.argv[1:]):
        s = p.read_text(encoding="utf-8")
        m = publishable(s)
        if m != s:
            p.write_text(m, encoding="utf-8")
            print("sanitized", p)
