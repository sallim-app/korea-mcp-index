#!/usr/bin/env python3
"""불러 보고 알게 된 것 — 수집 분야의 교정 (2026-08-19).

**분류가 검색어를 낳는다**(`categories.py`)는 수집엔 옳지만, 그 검색어가 그 서버의
정체를 정하지는 않는다. `mcp 네이버`로 잡힌 서버가 뉴스 배포 API일 수 있다.
실제로 도구를 부르기 전까지 우리는 그것을 알 방법이 없었다 — 그리고 모르는 채로
**그 서버를 남의 분야 질문으로 채점하고 순위를 매겼다.**

그건 측정이 아니라 오심이다. 한국일보 뉴스 서버에게 "요즘 많이 팔리는 상품이 뭐야"를
묻고 못 답했다고 순위를 내리는 것은 그 서버에 대해 아무것도 재지 않은 것과 같다.

그래서 규칙: **채점 과정에서 실제 주제가 다르다고 확인된 서버는 그 분야의 순위에서
뺀다.** 지우지는 않는다 — 「분야 교정」 구역에 실제로 무엇을 하는지와 함께 남긴다.
이것이 기치 ②(못 봄 ≠ 없음)를 우리 자신에게 적용하는 자리다: 우리가 잘못 넣은 것을
조용히 빼면 독자는 그 서버를 영영 못 본다.

각 항목의 `근거`는 `grades/<분야>.json`에 실제로 들어 있는 문장이다 —
`tests/test_render.py::test_misfiled_quotes_are_verbatim_from_grades`가
축자 대조로 검증한다. 우리가 지어낸 판정이 아니다.
"""

# 서버 → (수집된 분야, 실제 분야, 채점자 원문 발췌)
MISFILED: dict[str, tuple[str, str, str]] = {
    # 2026-12-01 월간 채점 회차 채점자 판정(근거는 grades/ 축자).
    "com.thequokkacompany/korea-tools": (
        "공공데이터·행정", "커머스·생활",
        "공공데이터를 조회하는 도구는 하나도 없다.",
    ),
    "io.github.CLNS-KR/clns": (
        "공공데이터·행정", "법령·판례",
        "공공데이터 조회 서버가 아니라 규제·법령 판정 서버다.",
    ),
    "chromato99/krx-rule-mcp": (
        "금융·증시", "법령·판례",
        "시세·실적 같은 시장 데이터 없이 규범 텍스트만 돌려준다.",
    ),
    "com.money2route/policy-fund": (
        "금융·증시", "공공데이터·행정",
        "시세·기업 실적이 아닌 정부 지원사업 공고 정보를 다룬다.",
    ),
    "com.hankookilbo.mcp/hankookilbo-mcp": (
        "커머스·생활", "미디어·뉴스",
        "상품·예약과는 무관한 미디어 서버다.",
    ),
    "com.saaskr/korean-saas-directory": (
        "커머스·생활", "디렉토리·개발자도구",
        "상품 판매나 예약을 하는 곳이 아니다.",
    ),
    # app.apick/finance(→핀테크·인증)·app.apick/business(→커머스·생활) 교정은 2026-12-01 회차에서 뺐다 —
    # 도구 목록이 바뀌어 다시 채점했고, 이번 채점자는 finance를 분야 '맞음'(환율·금리 도구), business를
    # '측정불가'(키 요구)로 판정했다. 교정은 채점자의 판정을 옮겨 적는 자리라 지난 판정을 잇지 않는다.
    # MosslandOpenDevs/alpha는 2026-08-19 회차에 여기(→미디어·뉴스) 있었다. 2026-10-01 정규
    # 회차 채점자는 같은 서버를 금융·증시 안에서 채점해 순위에 넣었고 분야 교정을 내지 않았다 —
    # 교정은 채점자의 판정을 옮겨 적는 자리이지 우리가 지난 판정을 이어 붙이는 자리가 아니다.
    "yousunjung84-edu/academyinfo-mcp": (
        "공공데이터·행정", "교육·문화",
        "이름과 달리 학원이 아니라 대학알리미 기반 고등교육 통계 서버로, "
        "공공데이터·행정 분야와는 주제가 다르며",
    ),
    # Choihello/startup-law-mcp는 여기 두지 않는다 — 창업 법령도 법령이라 **분야가 틀린 것이
    # 아니라 범위가 좁은 것**이고(공공계약 전용인 app.sallim/contract-compass를 법령 순위에 두는
    # 것과 같은 잣대, JUDGING.md 「채점자가 분야 교정을 제안해도 옮길 분야가 없으면」), 옮길
    # 분야도 없다(렌더 분야 목록에 창업 칸이 없어 '기타'=미채점 분야로밖에 못 옮긴다). 범위는 SCOPE에 적는다.
    # 이력: 2026-10-12 채점자 제안을 근거로 '기타'로 옮겨 순위에서 뺐는데, 이 주석과 JUDGING.md는
    # "옮기지 않았다"로 남아 공개 약속과 집행이 갈렸다 — 경쟁 서버만 빼고 우리 서버는 두는 비대칭.
    # 2026-11-19 원칙대로 되돌렸다(PROTOCOL 개정 이력 2026-11-19 행).
    # 2026-10-01 정규 회차 채점자의 분야 교정 2건(grades/공공데이터·행정.json 총평에서 축자).
    "app.apick/all": (
        "공공데이터·행정", "기타",  # 채점자 표기: 유료 범용 API 묶음
        "도구 115종이 계좌·신분증 진위확인, OCR, 웹검색, 영상·문서 변환 같은 유료 범용 API이고 "
        "인구 통계나 공공데이터포털 목록을 다루는 도구는 없다",
    ),
    "io.github.sean-park-funda/korea-data-mcp": (
        "공공데이터·행정", "기타",  # 채점자 표기: 관광·교통(CATS에 관광 칸이 없다)
        "도구 6종이 한국관광공사 관광정보, 시내버스 정류소, 기상 평년값뿐이라 공공데이터 목록 "
        "검색이나 인구 통계는 다루지 않는다",
    ),
    # 2026-11-03 정규 회차 채점자의 분야 교정(grades/<분야>.json `분류_교정_제안`에서 축자).
    "io.github.pipeworx-io/ecos-kr": (
        "공공데이터·행정", "금융·증시",
        "이 팩의 고유 도구 네 개가 모두 한국은행 ECOS 경제통계(통화·환율·금리·물가·GDP) 조회라 공공데이터·행정보다 금융·증시 분야의 서버다.",
    ),
    "kr.eocpa/mydart": (
        "공공데이터·행정", "금융·증시",
        "도구 전부가 DART 전자공시의 기업 공시·재무제표·감사보고서 조회라 공공데이터·행정이 아니라 금융·증시 분야의 서버다.",
    ),
    "bhyunco/korea-holiday-mcp": (
        "공공데이터·행정", "커머스·생활",
        "도구 6종이 모두 공휴일 확인·연휴·영업일 계산이라 일상 일정 계산용이며 공공데이터 조회 도구가 없다.",
    ),
    "com.easykmarket.vote/votebox-law": (
        "공공데이터·행정", "법령·판례",
        "도구가 법령 조문 원문·의결정족수·전자투표 근거 조문·가결 판정으로 이뤄진 단체 의결 법령 서버다.",
    ),
    "io.github.SongT-50/korean-agriculture-mcp": (
        "공공데이터·행정", "커머스·생활",
        "도구 6종이 모두 도매시장 농산물 경매가격·시장별 비교·가격 추이 조회라 생활 물가 영역이다.",
    ),
    "kr.ibtcc/competition-ratio": (
        "공공데이터·행정", "기타",
        "도구가 공기업 채용 경쟁률·채용 일정·공고와 어학 점수 환산이라 행정 데이터 조회가 아니라 취업 준비 도구다.",
    ),
    "kr.vlsi/vlsi-korea": (
        "금융·증시", "미디어·뉴스",
        "도구 대부분(기사 검색·최신 기사·일일 브리핑·뉴스 피드·용어집·Q&A·채용지수)이 반도체 산업 뉴스·지식 서비스이고 증시 도구는 반도체 관련 약 113종목의 지연 종가와 변동률 목록뿐이라 금융·증시 서버로 보기 어렵다.",
    ),
    "bootpay/bootpay-mcp": (
        "금융·증시", "핀테크·인증",
        "도구 9종이 전부 Bootpay 결제 연동용 SDK 버전·문서 검색·설정 체크리스트·CSP 허용목록이고 시세·공시 데이터 도구가 없다.",
    ),
    "com.oilpicker/oilpicker": (
        "금융·증시", "커머스·생활",
        "도구 5종이 지역화폐 주유 할인율·실질 연료가 계산·가맹점 검색·지역 목록·링크 생성뿐이고 증권 데이터 도구가 없다.",
    ),
    "io.github.richard-kim-79/jejusns": (
        "부동산", "커머스·생활",
        "도구 17개 중 부동산은 제주 매물 검색·저장과 제주 아파트 시세 통계 3개뿐이고 나머지는 게시글·피드·채용·병의원·관광 통계라, 이 서버는 부동산 서버가 아니라 제주 지역 생활 커뮤니티 서버다.",
    ),
    "com.selectbnbs/verify": (
        "커머스·생활", "공공데이터·행정",
        "도구가 숙박 리스팅을 정부 숙박업 인허가 원장과 대조하는 검증·조회 두 개뿐이고 상품 판매나 예약 도구가 없다.",
    ),
    "com.kimchi-sushi/agent-mcp": (
        "커머스·생활", "교육·문화",
        "도구가 한일 유학·워킹홀리데이 안내와 커뮤니티 게시글 검색·조회뿐이고 상품 판매나 예약 도구가 없다.",
    ),
    "com.kbeautyverified/ingredients": (
        "커머스·생활", "공공데이터·행정",
        "판매·구매·순위 기능 없이 식약처(MFDS)·EU CosIng·미국 FDA의 공식 규제 기록과 리콜 기록에 화장품 성분표를 대조하는 규제 조회 서버다.",
    ),
    "io.github.SongT-50/korean-news-mcp": (
        "커머스·생활", "미디어·뉴스",
        "도구가 카테고리별 뉴스·키워드 검색·트렌딩 헤드라인·기사 본문 읽기·일일 브리핑뿐이고 상품 판매나 예약 기능은 없다.",
    ),
    "io.github.Youjg25/maison-de-talents": (
        "커머스·생활", "기타",
        "도구가 백화점·면세점·명품 매장 판매직 채용공고 검색·상세·연봉 벤치마크뿐이라 상품 판매나 예약을 다루지 않는다.",
    ),
}

# 분야는 맞으나 **무엇을 주는지**가 독자의 기대와 다른 것. 순위에서 빼지 않는다 —
# 이건 오심이 아니라 그 서버의 성질이고, 성질을 모르고 쓰면 값을 헛짚는다.
SCOPE: dict[str, str] = {
    "haklaekim/public-data-lens":
        "카탈로그형 — 값이 아니라 데이터셋 위치를 준다",
    "obundh/korea-public-data-catalog-mcp":
        "카탈로그형 — 값이 아니라 데이터셋 위치를 준다",
    "com.airblockfz/seoul-apt-signal":
        "실거래가가 아니라 산식 미공개 매매신호. 분석 도구는 HTTP 402(사실상 유료)",
    "hlucent/realestate-stats-mcp":
        "개별 실거래가 아니라 한국부동산원 집계 통계표. 분당 3회 제한",
    "com.theprotoclinical/commerce":
        "특정 Shopify 스토어 한 곳의 결제 엔드포인트(UCP)",
    "Choihello/startup-law-mcp":
        "창업 법령 조문과 K-Startup 창업지원사업 전용 — 일반 법령 질문은 범위 밖",
    "ai.timeplex/booking":
        "뷰티·웰니스 예약. 등록 매장 18곳(2026-11-03 회차 확인)",
    "com.arcasos/arcasos-rentals":
        "주 단위 단기임차. 총계 미공시로 항상 10건에서 조용히 잘린다",
    # app.apick/all의 종전 문구("종류조차 확인할 수 없었다")는 2026-10-01 회차 채점자가 도구
    # 목록으로 종류를 확인해 분야 교정(MISFILED)으로 옮겼으므로 지웠다.
    # 한국 데이터 서버가 아니다. 다음 회차부터 모집단 밖이지만(PROTOCOL 개정 이력
    # 2026-09-14 — 필터는 이미 고쳤고 적용은 회차 사이 규칙을 지켜 다음 주부터다),
    # **이번 주 표에 실린 이상 그것이 무엇인지는 이번 주에 적는다.**
    "io.github.sadri-dridi/tz-asia-seoul":
        "한 저장소(named-mcp-utilities)·한 워커로 레지스트리에 수백 건을 등록한 범용 "
        "유틸리티 묶음(abs-ok·acre-to-m2·adler32-ok…) 중 한 조각. 한국 신호는 타임존 "
        "표기 Asia/Seoul뿐이고, 도구 30개도 한국용이 아니다",
}


# 운영자 자기공시 — **우리 서버에는 '미확인'을 쓰지 않는다** (2026-09-14).
#
# 계기. 모집단이 넓어진 첫 회차에 우리 `app.sallim/korea-stay`가 처음 표에 들어왔고,
# 셀프호스팅 축이 `unknown`("배포판도 공개 소스도 확인하지 못했다")으로 찍혔다. 그 값은
# **남의 서버에 쓰라고 만든 값**이다 — 못 봄 ≠ 없음(기치 ②). 우리 서버는 우리가 답을
# 안다: `sallim-app`에 korea-stay 저장소가 없다(2026-09-14 실측, GitHub API 공개 4건 =
# contract-compass·korea-realty·awesome-mcp-servers·korea-mcp-index).
#
# 우리가 지는 축에서 '미확인' 뒤에 숨는 것이 PROTOCOL ②가 막으려는 바로 그 동작이라,
# 우리 것에 한해 사실을 값으로 적고 렌더가 그것을 게시한다. 남의 서버에는 절대 쓰지
# 않는다 — 남의 저장소가 안 보이는 것은 비공개일 수도, 우리가 못 찾은 것일 수도 있다.
# 소스를 공개하면 축이 스스로 `source_only`가 되어 이 명단이 필요 없어진다(그때 지운다).
SOURCE_CLOSED: dict[str, str] = {
    "app.sallim/korea-stay": "공개 저장소가 없다 — 운영자가 스스로 밝힌다",
}


# 저장소가 옮겨간 것 — **같은 서버다**. 새 이름 → 옛 이름 (2026-08-24).
#
# 순위(ranking.json)·범위 공시(SCOPE)·분야 교정(MISFILED)은 전부 **이름**을 키로 붙는다.
# 이름이 바뀐 것을 모르면 그 서버는 "지난주에 죽고 이번 주에 새로 태어난" 것으로 게시된다 —
# 실제로 받아 둔 등수가 통째로 사라지고, 독자는 1위가 없어진 분야를 본다. 우리 잣대가
# 흔들린 것을 남의 서버가 바뀐 것처럼 싣는 자리라 조용히 넘기면 안 된다.
#
# **같은 서버라는 근거는 이름이 아니라 주소다.** 이름만 닮은 다른 서버를 여기 적으면
# 남이 받은 등수를 엉뚱한 서버에 옮겨 붙이게 된다 — 주소가 같을 때만 적는다.
RENAMED: dict[str, str] = {
    # haklaekim/public-data-lens → hike-lab/public-data-lens.
    # 근거 ①: 두 저장소의 README가 같은 커넥터를 선언한다
    #        (https://service.datahub.kr/projects/public-data-lens/mcp).
    # 근거 ②: 2026-08-19 측정본에서 두 이름의 remote.url이 같았다(그때는 둘 다 후보라
    #        주소 중복 제거가 합쳤고, 살아남은 이름이 haklaekim 쪽이라 등수도 거기 붙었다).
    # 근거 ③: 옛 경로는 GitHub 404이고 **리디렉트가 없다** — 그래서 자동으로는 못 잇는다.
    "hike-lab/public-data-lens": "haklaekim/public-data-lens",
    # hwain-hwang/Real-Estate-Location-Analyzer_MCP → hwain-ai/… (2026-09-14).
    # 근거 ①: 두 이름의 remote.url이 **바이트 동일**하다
    #        (https://immortal0900-real-estate-location-analyzer-mcp.hf.space/gradio_api/mcp/sse).
    # 근거 ②: 옛 경로가 GitHub API에서 **301**이다 — 계정 개명이라 리디렉트가 살아 있다
    #        (위 public-data-lens와 달리 자동으로도 이을 수 있었던 경우다).
    # 잇지 않으면 이번 주 표는 이 서버가 죽고 같은 주소의 다른 서버가 태어난 것처럼 읽힌다.
    "hwain-ai/Real-Estate-Location-Analyzer_MCP":
        "hwain-hwang/Real-Estate-Location-Analyzer_MCP",
    # yousunjung84-edu/academyinfo-mcp → io.github.yousunjung84-edu/academyinfo (2026-08-31).
    # **저장소가 옮겨간 것이 아니라 표시 이름의 출처가 바뀐 것이다.** 이번 회차에 레지스트리
    # 전수 스윕이 제대로 돌면서(version=latest) 이 서버의 레지스트리 등록이 처음 보였고,
    # 병합에서 레지스트리 이름이 GitHub 경로를 대체했다.
    # 근거 ①: 레지스트리 항목이 선언한 `repository.url`이 옛 이름 그 자체다
    #        (https://github.com/yousunjung84-edu/academyinfo-mcp) — 이름이 아니라 그 서버가
    #        스스로 가리킨 곳이라 주소 근거와 같은 무게다.
    # 근거 ②: 우리 병합이 두 원천을 한 후보로 합쳤다(sources = github + registry).
    # 잇지 않으면 MISFILED(분야 교정)가 옛 이름에만 붙어 있어 **채점자가 확인한 "실제로는
    # 교육·문화 서버다"가 표에서 통째로 사라진다** — 그러면 이 서버는 공공데이터·행정
    # 질문으로 매겨진 판정만 남긴 채 다시 그 분야에 서게 된다.
    "io.github.yousunjung84-edu/academyinfo": "yousunjung84-edu/academyinfo-mcp",
    # exclusiveyon-a11y/reevl-plugins → kr.co.reevl/reevl-mcp (2026-09-07).
    # **저장소가 사라졌고 레지스트리 이름만 남았다.** 지난주 표에서 이 서버는 GitHub 이름으로
    # 실려 있었고 레지스트리 이름은 그 줄의 `also_known_as`에 접혀 있었는데, 이번 주에
    # GitHub 쪽이 404가 되면서 남은 이름이 뒤바뀌었다.
    # 근거 ①: 두 주 모두 remote.url이 `https://reevl.co.kr/api/mcp`로 **같다** — 이 표의
    #        개명 판정 기준이 이름이 아니라 주소인 이유가 여기다.
    # 근거 ②: 지난주 측정본의 `also_known_as`가 두 이름을 이미 한 줄로 묶어 두었다.
    # 근거 ③: 옛 경로는 GitHub API 404(비공개·삭제·개명 중 하나이지 "없다"가 아니다).
    # 잇지 않으면 이 서버는 "지난주에 죽고 이번 주에 새로 태어난" 것으로 읽힌다 —
    # 실제로는 주소도 도구 7개도 그대로다.
    "kr.co.reevl/reevl-mcp": "exclusiveyon-a11y/reevl-plugins",
}



def _derive_renames() -> dict[str, str]:
    """**등수를 받은 이름이 측정본에 없으면 같은 주소의 지금 이름으로 잇는다**(2026-10-31).

    위 표는 손으로 적는다 — 그래서 사람이 알아챈 회차에만 잇는다. 판정 기준은 이미
    기계로 돌 수 있는 것("주소가 같을 때만")이고, 옛 이름의 마지막 게시 주소는 게시 이력
    원장(`published_history.json`, carryover.py)이 들고 있다. 판정 본체는
    `carryover.renamed_by_address`다 — 여기는 파일을 읽어 넘길 뿐이다.

    계기: `datagokr-dev/datagokr`(공공데이터·행정 1위)가 같은 저장소·같은 주소로 레지스트리
    이름 `dev.datagokr/datagokr`가 되자 1위 자리가 "이번 주 후보에서 빠졌다"로 비었다.
    academyinfo(2026-08-31)와 같은 경로인데 그때는 사람이 위 표에 한 줄 적어 이었다.

    렌더·사이트·테스트가 모두 이 모듈의 `RENAMED`를 읽으므로 여기서 한 번 채우면 셋이
    같은 표를 본다(한쪽만 채우면 표와 검사가 어긋나고 그 어긋남은 조용하다).
    파일이 없으면 아무것도 잇지 않는다 — 모르는 것을 잇지 않는다.
    """
    import json
    import os

    import carryover
    root = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(root, "ranking.json"), encoding="utf-8") as f:
            rk = json.load(f)["items"]
        with open(os.path.join(root, "measured.json"), encoding="utf-8") as f:
            items = json.load(f)["items"]
        ledger = carryover.load(os.path.join(root, carryover.LEDGER))
    except (OSError, ValueError, KeyError):
        return {}
    ranked = {t["name"] for v in rk.values() for t in v["top"]}
    # 손으로 적은 쌍이 이미 다루는 이름은 건드리지 않는다.
    ranked -= set(RENAMED.values())
    got = carryover.renamed_by_address(ledger, items, ranked)
    return {n: o for n, o in got.items() if n not in RENAMED}


# 원장에서 주소로 이은 쌍(등수를 받은 옛 이름 → 지금 이름). 손으로 적은 쌍과 구분해 둔다 —
# 이 쌍은 **등수를 잇기 위해** 생긴 것이라, 이름으로 붙은 분류도 등수를 받은 쪽을 따른다
# (`classification_with_renames`).
DERIVED_RENAMED: dict[str, str] = _derive_renames()
RENAMED.update(DERIVED_RENAMED)


def classification_with_renames(cls: dict) -> dict:
    """이름으로 붙은 LLM 분류를 개명 쌍을 따라 잇는다. `cls`(이름 → 레코드)의 사본을 돌려준다.

    손으로 적은 쌍: 새 이름에 분류가 없을 때만 옛 것을 쓴다(SCOPE·MISFILED와 같은 규칙).
    주소로 이은 쌍(`DERIVED_RENAMED`): **등수를 받은 옛 이름의 분류를 쓴다.** 순위는 매월
    첫 화요일(14:00 KST)에만 다시 매기고, 그 등수는 옛 이름의 분야에서 채점자가 실제 질문으로 받은 것이다.
    주간 회차에서 새 이름에 붙은 분류 한 줄이 그 분야를 바꾸면 **재채점 없이 등수가
    사라진다** — 이 회차가 하면 안 되는 일이다(실측 2026-10-31: `land.moss/alpha-mcp`는
    새 이름으로 '미디어·뉴스·데이터 제공형 아님'이 붙었고, 옛 이름 `MosslandOpenDevs/alpha`는
    금융·증시 4위로 DART 대조 값이 맞았다). 다음 채점 회차가 새 이름으로 다시 판정한다.
    """
    out = dict(cls)
    for new, old in RENAMED.items():
        if old not in cls:
            continue
        if new in DERIVED_RENAMED or new not in cls:
            out[new] = {**cls[old], "name": new, "inherited_from": old}
    return out


# 이름만 바뀐 서버가 옛 이름으로 받아 둔 공시를 그대로 잇는다. 손으로 두 번 적지 않는다 —
# 한쪽만 고치면 표와 근거가 어긋나고, 그 어긋남은 조용하다.
for _new, _old in RENAMED.items():
    if _old in SCOPE and _new not in SCOPE:
        SCOPE[_new] = SCOPE[_old]
    if _old in MISFILED and _new not in MISFILED:
        MISFILED[_new] = MISFILED[_old]


def misfiled_in(category: str) -> dict[str, tuple[str, str, str]]:
    return {k: v for k, v in MISFILED.items() if v[0] == category}



# 저장소가 옮겨간 경로 — **GitHub은 301로 이어 주지만 우리 산출물은 안 이어 준다.**
#
# 계기(2026-08-31): 레지스트리 전수 스윕이 제대로 돌자 우리가 옛날에 등록해 둔
# `build.naru/contract-compass`가 보였다. 그 등록의 `repository.url`이 **이전 개인 계정
# 경로**여서, 무응답 표에 그 경로가 그대로 실릴 뻔했다(회귀 `test_no_private_or_personal_paths`가
# 막았다). 옛 경로는 GitHub API가 `Moved Permanently`로 답한다 — 즉 저장소는 조직으로
# 옮겨갔고, 옛 경로를 그대로 싣는 것은 **지금 없는 곳을 가리키는 것**이다.
#
# 링크만 갈아 끼우는 것이지 무응답 사실을 지우는 게 아니다. 우리 옛 주소가 죽었다는 것은
# 우리에게 불리한 사실이고 그대로 게시한다(PROTOCOL.md ②).
MOVED_REPO: dict[str, str] = {
    "kwenhwang/contract-compass": "sallim-app/contract-compass",
}


def fix_repo_url(url: str | None) -> str | None:
    """옮겨간 저장소 경로를 현재 경로로 고친다. 모르는 주소는 그대로 돌려준다."""
    if not url:
        return url
    for old, new in MOVED_REPO.items():
        if f"github.com/{old}" in url:
            return url.replace(f"github.com/{old}", f"github.com/{new}")
    return url


if __name__ == "__main__":
    print(f"분야 교정 {len(MISFILED)}건 · 범위 공시 {len(SCOPE)}건 · 개명 {len(RENAMED)}건")
    for n, (was, now, why) in MISFILED.items():
        print(f"  {n:<42} {was} → {now}")
    for n, o in RENAMED.items():
        print(f"  개명 {o} → {n}")
