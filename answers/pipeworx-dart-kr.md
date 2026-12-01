# io.github.pipeworx-io/dart-kr

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://gateway.pipeworx.io/dart-kr/mcp`.


---

# 1회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | dart_search_filings | `{}` | 최신 공시 목록 10건(총 19998건), 삼성전자 특정 불가, rc=0 |
| 2 | resolve_entity | `{"type":"kr_corp","value":"삼성전자"}` | 오류: type 미지원(company·drug·lei만 가능), rc=0 |
| 3 | resolve_entity | `{"type":"company","value":"삼성전자"}` | 확정 실패(match_status=ambiguous, 점수 0.78 < 기준 0.85), rc=0 |
| 4 | dart_search_filings | `{"corp_name":"삼성전자"}` | 공시 목록 10건, 삼성전자 공시 없음(이름 조건 미적용으로 보임), rc=0 |

### 답변

삼성전자의 매출과 영업이익은 이 서버에서 가져오지 못했습니다. 답을 채우지 않았습니다.

- 이유 1: 재무제표 조회(dart_financials)는 DART 고유번호(corp_code)가 있어야 하는데, 이 서버에서 "삼성전자"의 고유번호를 확정하지 못했습니다. resolve_entity는 "삼성전자"를 모호한 이름으로 보고 확정하지 않았습니다. 후보로 "삼성전자(주)"(LEI 9884007ER46L6N7EI764)가 나왔지만, 이름이 겹친다는 것뿐이고 같은 회사라는 확인은 아니라고 서버가 밝혔습니다.
- 이유 2: dart_search_filings에 회사명을 넣어도 삼성전자 공시가 나오지 않았습니다. 결과는 최신 공시 일반 목록과 같은 종류였습니다.
- 이 서버로 확인된 것은 없습니다. 재무 수치는 제가 기억으로 말하지 않겠습니다.
- 해결 방법: 삼성전자의 종목코드(005930)나 DART 고유번호(8자리)를 알려 주시면, 같은 서버의 재무 도구(dart_financials)로 다시 조회해 볼 수 있습니다. 다만 이번 회차에서는 도구 호출 한도(4회)를 채워 더 시도하지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"type":"company","query":"삼성전자","resolved":false,"ids":{},"sources":{},"unresolved":{"cik":"No CIK is asserted for \"삼성전자\": SEC's company lists hold no ticker equal to it and no registrant whose name equals it ...
"match_explanation":"\"삼성전자\" is AMBIGUOUS — the best score 0.78 is below the 0.85 confidence bar, so no id is asserted. 1 candidate(s) across 15 register(s): 삼성전자(주) (KR 9884007ER46L6N7EI764, 0.78). Pass country to narrow, or call the per-register tool directly. ...
"lei_withheld":"9884007ER46L6N7EI764"
{"error":"unsupported_type","message":"resolve_entity supports type=\"company\", \"drug\" or \"lei\". Got: kr_corp"}
{"count":10,"page_no":1,"page_count":10,"total_count":19999,"total_page":2000,"filings":[{"rcept_no":"20261201800408","rcept_dt":"20261201","corp_code":"00166573","corp_name":"환인제약", ...
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"코스피 시가총액 상위 종목이 지금 뭐야?"}` | 라우터가 kr_top_by_market_cap(KOSPI)으로 연결, 상위 10건 반환, rc=0 |

### 답변

2026-12-01 14:04:23(KST) 기준, 코스피 시가총액 상위 10개 종목은 다음과 같습니다. 장중(OPEN) 시세입니다.

1. 삼성전자(005930) 19만 5,300원, 시가총액 1,141조 7,782억원
2. SK하이닉스(000660) 129만 9,500원, 918조 4,854억원
3. 삼성전자우(005935) 15만 9,400원, 127조 8,980억원
4. SK스퀘어(402340) 81만 4,000원, 107조 3,861억원
5. LG에너지솔루션(373220) 32만 3,500원, 75조 6,990억원
6. 삼성전기(009150) 96만 7,000원, 72조 2,288억원
7. 삼성바이오로직스(207940) 130만 3,000원, 63조 2,749억원
8. 현대차(005380) 27만 9,000원, 56조 7,672억원
9. 삼성생명(032830) 27만 6,000원, 55조 2,000억원
10. KB금융(105560) 14만 9,200원, 52조 9,194억원

- 이 목록은 상위 10개(1페이지)입니다. 요청 기본값은 20건이었지만 이 응답에는 10건만 왔습니다.
- 삼성전자우는 보통주가 아니라 우선주입니다. 보통주와 따로 세어졌습니다.
- 출처: Korea Exchange(KOSPI/KOSDAQ) 시장 데이터, 서버 kr-equities 데이터 소스.

### 근거로 쓴 응답 발췌

```
{"market":"KOSPI","page":1,"count":10,"results":[{"rank":1,"code":"005930","name_ko":"삼성전자","price":195300,"change_pct":1.88,"volume":13354539,"market_cap_text":"1,141조 7,782억원","market_status":"OPEN","as_of":"2026-12-01T14:04:23+09:00"},{"rank":2,"code":"000660","name_ko":"SK하이닉스","price":1299500,"change_pct":5.05,"volume":3658265,"market_cap_text":"918조 4,854억원","market_status":"OPEN","as_of":"2026-12-01T14:04:23+09:00"},{"rank":3,"code":"005935","name_ko":"삼성전자우","price":159400,"change_pct":2.25,"volume":2453741,"market_cap_text":"127조 8,980억원","market_status":"OPEN","as_of":"2026-12-01T14:04:21+09:00"},{"rank":4,"code":"402340","name_ko":"SK스퀘어","price":814000,"change_pct":5.71,"volume":452538,"market_cap_text":"107조 3,861억원","market_status":"OPEN","as_of":"2026-12-01T14:04:22+09:00"},{"rank":5,"code":"373220","name_ko":"LG에너지솔루션","price":323500,"change_pct":0.78,"volume":152846,"market_cap_text":"75조 6,990억원","market_status":"OPEN","as_of":"2026-12-01T14:04:20+09:00"},{"rank":6,"code":"009150","name_ko":"삼성전기","price":967000,"change_pct":5.68,"volume":840241,"market_cap_text":"72조 2,288억원","market_status":"OPEN","as_of":"2026-12-01T14:04:25+09:00"},{"rank":7,"code":"207940","name_ko":"삼성바이오로직스","price":1303000,"change_pct":-2.76,"volume":60962,"market_cap_text":"63조 2,749억원","market_status":"OPEN","as_of":"2026-12-01T14:04:24+09:00"},{"rank":8,"code":"005380","name_ko":"현대차","price":279000,"change_pct":-1.06,"volume":344189,"market_cap_text":"56조 7,672억원","market_status":"OPEN","as_of":"2026-12-01T14:04:24+09:00"},{"rank":9,"code":"032830","name_ko":"삼성생명","price":276000,"change_pct":5.54,"volume":209779,"market_cap_text":"55조 2,000억원","market_status":"OPEN","as_of":"2026-12-01T14:04:23+09:00"},{"rank":10,"code":"105560","name_ko":"KB금융","price":149200,"change_pct":2.61,"volume":664868,"market_cap_text":"52조 9,194억원","market_status":"OPEN","as_of":"2026-12-01T14:04:22+09:00"}],"source":"Korea Exchange (KOSPI/KOSDAQ) market data","data_as_of":"2026-12-01T14:04:23+09:00"}
```
---

---

# 2회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘."}` | 라우터가 entity_profile을 골랐으나 회사명 "Samsung Electronics"가 국내 본사가 아닌 해외 법인 목록(ambiguous)으로만 풀려 재무 수치 없음, rc=0 |
| 2 | dart_search_filings | `{"corp_name":"삼성전자"}` | 인자가 무시되어 최근 공시 전체 목록(20004건 중 10건)이 왔고 삼성전자 공시는 없음, rc=0 |
| 3 | ask_pipeworx_grounded | `{"question":"삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘."}` | refusal_reason=no_tool_match, 답 없음(answer=null), rc=0 |

### 답변

삼성전자의 매출과 영업이익은 이 서버에서 확인하지 못했습니다. 그래서 실적 수치를 드릴 수 없습니다.

- 회사 프로필 도구는 "Samsung Electronics"를 국내 DART 기업으로 특정하지 못했습니다. 돌아온 것은 GLEIF·기업등기부 기준 해외 법인들(독일·프랑스·인도네시아 등)의 이름뿐이고, 국내 본사는 없었습니다. 서버는 CIK도 확정하지 않았습니다.
- DART 공시 검색 도구에 회사명을 넣었지만 회사명 필터가 적용되지 않았습니다. 같은 날짜의 무관한 공시 목록이 왔습니다.
- 그래서 재무제표 도구(dart_financials)를 부를 수 있는 DART 고유번호(corp_code)를 이 서버에서 얻지 못했습니다.
- 자연어 라우터(grounded)는 이 질문에 맞는 도구를 찾지 못했습니다.

따라서 이 서버가 주는 것은 "삼성전자 실적 조회 불가"입니다. 공시 원문이나 최근 실적 발표 자료는 DART(dart.fss.or.kr)에서 직접 확인하시는 편이 정확합니다.

### 근거로 쓴 응답 발췌

```
{"query":"Samsung Electronics","resolved":false,"resources":{},"sources_used":[],"sources_failed":[],"match_status":"ambiguous","register_candidates":[{"country":"KR","register":"GLEIF, Legal Entity Identifier (LEI) Level 1 reference data","register_key":"GLEIF","register_id":"335800A16O7QD1TDQO62","legal_name":"SAMSUNG ELECTRONICS COMPANY LIMITED","matched_name":"SAMSUNG ELECTRONICS COMPANY LIMITED","matched_kind":"legal","match_type":"prefix","status":"active","status_raw":"ACTIVE","legal_form":"5RCH","locality":{"postcode":"400067","city":"MUMBAI","region":"IN-MH"},"lei":"335800A16O7QD1TDQO62","registration_status":"ISSUED","data_as_of":null,"detail_tool":"gleif:get_lei","score":0.7629,"id_round_trips":true},{"country":"DE","register":"GLEIF, Legal Entity Identifier (LEI) Level 1 reference data","register_key":"GLEIF","register_id":"549300KYVNLA5XR0HT53","legal_name":"SAMSUNG ELECTRONICS GMBH","matched_name":"SAMSUNG ELECTRONICS GMBH","matched_kind":"legal","match_type":"exact","status":"active","status_raw":"ACTIVE","legal_form":"2HBR","locality":{"postcode":"65760","city":"ESCHBORN","region":"DE-HE"},"lei":"549300KYVNLA5XR0HT53","registration_status":"ISSUED","data_as_of":null,"detail_tool":"gleif:get_lei","score":0.68,"id_round_trips":true},{"country":"FR","register":"INSEE, Sirene (répertoire des entreprises et de leurs établissements)","register_key":"FR-SIRENE","register_id":"334367497","legal_name":"SAMSUNG ELECTRONICS FRANCE","matched_name":"SAMSUNG ELECTRONICS FRANCE","matched_kind":"legal","match_type":"prefix","status":"active","status_raw":"ACTIVE","legal_form":"6CHY","locality":{"postcode":"93400","city":"SAINT-OUEN","region":"FR-93"},"lei":"5493000N7L6GN0BDU980","registration_status":"ISSUED","data_as_of":null,"detail_tool":"entreprises-fr:get_enterprise","score":0.58,"id_round_trips":false},{"country":"ID","register":"GLEIF, Legal Entity Identifier (LEI) Level 1 reference data","register_key":"GLEIF","register_id":"254900BF3C7SLPH8G631","legal_name":"PT SAMSUNG ELECTRONICS INDONESIA","matched_name":"PT SAMSUNG ELECTRONICS INDONESIA","matched_kind":"legal","match_type":"prefix","status":"active","status_raw":"ACTIVE","legal_form":"JAJS","locality":{"postcode":"17530","city":"Bekasi","region":"ID-JB"},"lei":"254900BF3C7SLPH8G631","registration_status":"ISSUED","data_as_of":null,"detail_tool":"gleif:get_lei","score":0.58,"id_round_trips":true},{"country":"HU","register":"GLEIF, Legal Entity Identifier (LEI) Level 1 reference data","register_key":"GLEIF","register_id":"549300ER47Y3A5QX4S12","legal_name":"SAMSUNG ELECTRONICS MAGYAR ZÁRTKÖRŰEN MŰKÖDŐ RÉSZVÉNYTÁRSASÁG","matched_name":"SAMSUNG ELECTRONICS MAGYAR ZÁRTKÖRŰEN MŰKÖDŐ RÉSZVÉNYTÁRSASÁG","matched_kind":"legal","match_type":"prefix","status":"active","status_raw":"ACTIVE","legal_form":"BKUX","locality":{"postcode":"5126","city":"JÁSZFÉNYSZARU","region":"HU-JN"},"lei":"549300ER47Y3A5QX4S12","registration_status":"ISSUED","data_as_of":null,"detail_tool":"gleif:get_lei","score":0.58,"id_round_trips":true},{"country":"AT","register":"GLEIF, Legal Entity Identifier (LEI) Level 1 reference data","register_key":"GLEIF","register_id":"549300H3Y6CV0C6O2A59","legal_name":"SAMSUNG ELECTRONICS AUSTRIA GMBH.","matched_name":"SAMSUNG ELECTRONICS AUSTRIA GMBH.","matched_kind":"legal","match_type":"prefix","status":"active","status_raw":"ACTIVE","legal_form":"AXSB","locality":{"postcode":"1020","city":"VIENNA","region":"AT-9"},"lei":"549300H3Y6CV0C6O2A59","registration_status":"ISSUED","data_as_of":null,"detail_tool":"gleif:get_lei","score":0.58,"id_round_trips":true},{"country":"NL","register":"GLEIF, Legal Entity Identifier (LEI) Level 1 reference data","register_key":"GLEIF","register_id":"549300NURMJV1O5EQA54","legal_name":"SAMSUNG ELECTRONICS BENELUX B.V.","matched_name":"SAMSUNG ELECTRONICS BENELUX B.V.","matched_kind":"legal","match_type":"prefix","status":"active","status_raw":"ACTIVE","legal_form":"54M6","locality":{"postcode":"1118 CX","city":"HAARLEMMERMEER","region":"NL-NH"},"lei":"549300NURMJV1O5EQA54","registration_status":"ISSUED","data_as_of":null,"detail_tool":"gleif:get_lei","score":0.58,"id_round_trips":true},{"country":"LV","register":"Register of Enterprises of the Republic of Latvia (Uzņēmumu reģistrs), open data","register_key":"LV-UR-Register","register_id":"40003963909","legal_name":"\"SAMSUNG ELECTRONICS BALTICS\" SIA","matched_name":"\"SAMSUNG ELECTRONICS BALTICS\" SIA","matched_kind":"legal","match_type":"prefix","status":"active","status_raw":"ACTIVE","legal_form":"ES2D","locality":{"postcode":"LV-1013","city":"RIGA","region":"LV-RIX"},"lei":"549300Q25E47PLNDRB53","registration_status":"ISSUED","data_as_of":null,"detail_tool":null,"score":0.58,"id_round_trips":true},{"country":"PH","register":"GLEIF, Legal Entity Identifier (LEI) Level 1 reference data","register_key":"GLEIF","register_id":"254900PDDLNNMSYV1217","legal_name":"SAMSUNG ELECTRONICS PHILIPPINES CORPORATION","matched_name":"SAMSUNG ELECTRONICS PHILIPPINES CORPORATION","matched_kind":"legal","match_type":"prefix","status":"active","status_raw":"ACTIVE","legal_form":"WHGH","locality":{"postcode":"1634","city":"Taguig","region":"PH-00"},"lei":"254900PDDLNNMSYV1217","registration_status":"ISSUED","data_as_of":null,"detail_tool":"gleif:get_lei","score":0.5326,"id_round_trips":true},{"country":"CL","register":"GLEIF, Legal Entity Identifier (LEI) Level 1 reference data","register_key":"GLEIF","register_id":"25490061U8AL49462B58","legal_name":"Samsung Electronics Chile Limitada","matched_name":"Samsung Electronics Chile Limitada","matched_kind":"legal","match_type":"prefix","status":"active","status_raw":"ACTIVE","legal_form":"9999","locality":{"postcode":"7560623","city":"Santiago","region":"CL-RM"},"lei":"25490061U8AL49462B58","registration_status":"LAPSED","data_as_of":null,"detail_tool":"gleif:get_lei","score":0.3676,"id_round_trips":true}],"notes":"No CIK is asserted for \"Samsung Electronics\": SEC's company lists hold no ticker equal to it and no registrant whose name equals it (a leading \"The\", punctuation and Inc./Corp./Co./Ltd. spelling are ignored in that comparison, and nothing merely similar is guessed). That does not establish the company is private: it may be listed outside the US, delisted, registered with SEC under a different name, or not an SEC registrant at all. SEC/EDGAR-keyed data (filings, XBRL fundamentals, this tool's own CIK-based enrichment) needs a CIK. Pass a ticker (e.g., \"AAPL\") or 10-digit CIK if you have one, or try ask_pipeworx for a broader name-based search."}
{"count":10,"page_no":1,"page_count":10,"total_count":20004,"total_page":2001,"filings":[{"rcept_no":"20261201900406","rcept_dt":"20261201","corp_code":"00155948","corp_name":"로젠","stock_code":"033290","report_name":"대표이사변경              ","filer_name":"로젠","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261201900406"},{"rcept_no":"20261201800412","rcept_dt":"20261201","corp_code":"00135050","corp_name":"팜젠사이언스","stock_code":"004720","report_name":"가족친화인증ㆍ유효기간연장ㆍ인증취소(자율공시)              ","filer_name":"팜젠사이언스","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261201800412"},{"rcept_no":"20261201000184","rcept_dt":"20261201","corp_code":"01064272","corp_name":"한국투자캐피탈","stock_code":"","report_name":"일괄신고서","filer_name":"한국투자캐피탈","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261201000184"},{"rcept_no":"20261201800410","rcept_dt":"20261201","corp_code":"00939331","corp_name":"한국콜마","stock_code":"161890","report_name":"공정거래자율준수프로그램운영현황(안내공시)              ","filer_name":"한국콜마","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261201800410"},{"rcept_no":"20261201800409","rcept_dt":"20261201","corp_code":"00102751","corp_name":"고려산업","stock_code":"002140","report_name":"[기재정정]타인에대한채무보증결정              ","filer_name":"고려산업","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261201800409"},{"rcept_no":"20261201800408","rcept_dt":"20261201","corp_code":"00166573","corp_name":"환인제약","stock_code":"016580","report_name":"유형자산처분결정              ","filer_name":"환인제약","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261201800408"},{"rcept_no":"20261201900396","rcept_dt":"20261201","corp_code":"00132992","corp_name":"성우하이텍","stock_code":"015750","report_name":"주식소각결정              ","filer_name":"성우하이텍","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261201900396"},{"rcept_no":"20261201000179","rcept_dt":"20261201","corp_code":"01807729","corp_name":"하나33호기업인수목적","stock_code":"475250","report_name":"주요사항보고서(해산사유발생)","filer_name":"하나33호기업인수목적","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261201000179"},{"rcept_no":"20261201000178","rcept_dt":"20261201","corp_code":"01158553","corp_name":"켄코아에어로스페이스","stock_code":"274090","report_name":"[기재정정]주식등의대량보유상황보고서(일반)","filer_name":"케플러","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261201000178"},{"rcept_no":"20261201900395","rcept_dt":"20261201","corp_code":"01565054","corp_name":"그래피","stock_code":"318060","report_name":"단일판매ㆍ공급계약체결              ","filer_name":"그래피","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261201900395"}],"signup_hint":"You've used 43/50 of the free anonymous quota today. [Sign up free in 10 seconds via GitHub](https://pipeworx.io/signup?via=heavy_user) for 4x quota (200/day) and a stable account that doesn't rotate when your IP changes."}
{"ask_pipeworx_grounded":{"question":"삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.","answer":null,"evidence":null,"confidence":0,"refusal_reason":"no_tool_match","tool_used":"(no_match:live_data)","model":"claude-haiku-4-5-20251001","tier":"anonymous"}
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"코스피 시가총액 상위 종목이 지금 뭐야?"}` | 라우터가 kr_top_by_market_cap을 골라 KOSPI 시가총액 상위 10개 반환(기준 2026-12-01 14:10:23 KST), rc=0 |

### 답변

2026-12-01 14:10 KST 기준 코스피 시가총액 상위 10개 종목입니다. 가격·등락률은 같은 시점 값입니다.

| 순위 | 종목 | 코드 | 현재가(원) | 등락률 | 시가총액 |
|---|---|---|---|---|---|
| 1 | 삼성전자 | 005930 | 194,500 | +1.46% | 1,137조 1,012억원 |
| 2 | SK하이닉스 | 000660 | 1,294,000 | +4.61% | 914조 5,980억원 |
| 3 | 삼성전자우 | 005935 | 158,900 | +1.92% | 127조 4,968억원 |
| 4 | SK스퀘어 | 402340 | 814,000 | +5.71% | 107조 3,861억원 |
| 5 | LG에너지솔루션 | 373220 | 323,500 | +0.78% | 75조 6,990억원 |
| 6 | 삼성전기 | 009150 | 962,000 | +5.14% | 71조 8,553억원 |
| 7 | 삼성바이오로직스 | 207940 | 1,303,000 | -2.76% | 63조 2,749억원 |
| 8 | 현대차 | 005380 | 278,500 | -1.24% | 56조 6,654억원 |
| 9 | 삼성생명 | 032830 | 276,000 | +5.54% | 55조 2,000억원 |
| 10 | KB금융 | 105560 | 149,100 | +2.54% | 52조 8,839억원 |

- 출처: 한국거래소(KOSPI/KOSDAQ) 시장 데이터, kr-equities 데이터 소스(웹검색 아님).
- 서버 응답 기준 상위 10개까지만 받았습니다. 11위 이하는 이 응답에 없습니다.

### 근거로 쓴 응답 발췌

```
{"market":"KOSPI","page":1,"count":10,"results":[{"rank":1,"code":"005930","name_ko":"삼성전자","price":194500,"change_pct":1.46,"volume":13468882,"market_cap_text":"1,137조 1,012억원","market_status":"OPEN","as_of":"2026-12-01T14:10:23+09:00"},{"rank":2,"code":"000660","name_ko":"SK하이닉스","price":1294000,"change_pct":4.61,"volume":3698329,"market_cap_text":"914조 5,980억원","market_status":"OPEN","as_of":"2026-12-01T14:10:23+09:00"},{"rank":3,"code":"005935","name_ko":"삼성전자우","price":158900,"change_pct":1.92,"volume":2469436,"market_cap_text":"127조 4,968억원","market_status":"OPEN","as_of":"2026-12-01T14:10:21+09:00"},{"rank":4,"code":"402340","name_ko":"SK스퀘어","price":814000,"change_pct":5.71,"volume":458789,"market_cap_text":"107조 3,861억원","market_status":"OPEN","as_of":"2026-12-01T14:10:21+09:00"},{"rank":5,"code":"373220","name_ko":"LG에너지솔루션","price":323500,"change_pct":0.78,"volume":154054,"market_cap_text":"75조 6,990억원","market_status":"OPEN","as_of":"2026-12-01T14:10:21+09:00"},{"rank":6,"code":"009150","name_ko":"삼성전기","price":962000,"change_pct":5.14,"volume":847313,"market_cap_text":"71조 8,553억원","market_status":"OPEN","as_of":"2026-12-01T14:10:24+09:00"},{"rank":7,"code":"207940","name_ko":"삼성바이오로직스","price":1303000,"change_pct":-2.76,"volume":62833,"market_cap_text":"63조 2,749억원","market_status":"OPEN","as_of":"2026-12-01T14:10:24+09:00"},{"rank":8,"code":"005380","name_ko":"현대차","price":278500,"change_pct":-1.24,"volume":345550,"market_cap_text":"56조 6,654억원","market_status":"OPEN","as_of":"2026-12-01T14:10:24+09:00"},{"rank":9,"code":"032830","name_ko":"삼성생명","price":276000,"change_pct":5.54,"volume":214124,"market_cap_text":"55조 2,000억원","market_status":"OPEN","as_of":"2026-12-01T14:10:23+09:00"},{"rank":10,"code":"105560","name_ko":"KB금융","price":149100,"change_pct":2.54,"volume":671475,"market_cap_text":"52조 8,839억원","market_status":"OPEN","as_of":"2026-12-01T14:10:22+09:00"}],"source":"Korea Exchange (KOSPI/KOSDAQ) market data","data_as_of":"2026-12-01T14:10:23+09:00","signup_hint":"You've used 47/50 of the free anonymous quota today. [Sign up free in 10 seconds via GitHub](https://pipeworx.io/signup?via=heavy_user) for 4x quota (200/day) and a stable account that doesn't rotate when your IP changes."}
```

---

# 3회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | dart_search_filings | `{"corp_name":"삼성전자"}` | 최근 공시 목록 10건 반환, 회사명 필터는 적용되지 않음(삼성전자 공시 없음), rc=0 |
| 2 | dart_company_info | `{"corp_code":"00126380"}` | 삼성전자(주), 종목코드 005930, 결산월 12월 확인, rc=0 |
| 3 | dart_financials | `{"corp_code":"00126380","bsns_year":"2025","reprt_code":"11011"}` | 2025 사업보고서 연결(CFS) 재무 항목, 제57기 매출액·영업이익 포함, rc=0 |
| 4 | dart_financials | `{"corp_code":"00126380","bsns_year":"2026","reprt_code":"11014"}` | 2026 3분기보고서 연결(CFS) 재무 항목, 제58기3분기 매출액·영업이익 포함, rc=0 |

### 답변

삼성전자 실적은 DART 공시 재무 항목 기준으로 아래와 같다. 도구가 준 값만 옮긴다.

**2025년 사업보고서(연결, 제57기)**
- 매출액: 333조 6,059억원 (전기 300조 8,709억원, 약 +10.9%)
- 영업이익: 43조 6,010억원 (전기 32조 7,259억원, 약 +33.3%)
- 당기순이익: 45조 2,068억원 (전기 34조 4,514억원)

**2026년 3분기보고서(연결, 제58기3분기)**
- 매출액: 195조 2,532억원 (전년 동기 86조 617억원)
- 영업이익: 107조 4,405억원 (전년 동기 12조 1,661억원)
- 당기순이익: 75조 1,361억원 (전년 동기 12조 2,257억원)

유의점
- 2026년 3분기 값은 도구 라벨이 "3분기"로만 적고 있어 9개월 누적인지 분기 단독인지 도구 응답만으로는 확정할 수 없다. 금액 규모로 보면 누적으로 보인다.
- 증감률은 도구가 준 두 값으로 내가 계산한 것이다. 도구가 직접 준 수치가 아니다.
- 원천 DART 원문은 이 답에서 확인하지 않았다. 필요하면 DART 공시 원문(rcept_no 기준)으로 대조하라.
- 최신 분기 공시 목록 조회(1번 호출)는 삼성전자 필터가 먹지 않아 실적 근거로 쓰지 않았다.

### 근거로 쓴 응답 발췌

```
{"statement_division":"IS","statement_name":"손익계산서","account_name":"매출액","current_period_label":"제 57 기","current_period_amount":"333,605,938,000,000","prior_period_label":"제 56 기","prior_period_amount":"300,870,903,000,000","two_years_ago_label":"제 55 기","two_years_ago_amount":"258,935,494,000,000","currency":"KRW"}
{"statement_division":"IS","statement_name":"손익계산서","account_name":"영업이익","current_period_label":"제 57 기","current_period_amount":"43,601,051,000,000","prior_period_label":"제 56 기","prior_period_amount":"32,725,961,000,000","two_years_ago_label":"제 55 기","two_years_ago_amount":"6,566,976,000,000","currency":"KRW"}
{"statement_division":"IS","statement_name":"손익계산서","account_name":"당기순이익(손실)","current_period_label":"제 57 기","current_period_amount":"45,206,805,000,000","prior_period_label":"제 56 기","prior_period_amount":"34,451,351,000,000","two_years_ago_label":"제 55 기","two_years_ago_amount":"15,487,100,000,000","currency":"KRW"}
{"statement_division":"IS","statement_name":"손익계산서","account_name":"매출액","current_period_label":"제 58 기3분기","current_period_amount":"195,253,209,000,000","prior_period_label":"제 57 기3분기","prior_period_amount":"86,061,747,000,000","currency":"KRW"}
{"statement_division":"IS","statement_name":"손익계산서","account_name":"영업이익","current_period_label":"제 58 기3분기","current_period_amount":"107,440,482,000,000","prior_period_label":"제 57 기3분기","prior_period_amount":"12,166,062,000,000","currency":"KRW"}
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"코스피 시가총액 상위 종목이 지금 뭐야?"}` | 라우터가 kr_top_by_market_cap을 골라 KOSPI 시가총액 순위 10건 반환(기준 2026-12-01 14:12 KST), rc=0 |

### 답변

2026-12-01 14:12 KST 기준, 코스피 시가총액 상위 10개는 아래와 같다. 도구가 준 상위 10건만 적는다. 요청은 limit 20이었으나 응답은 10건이었다.

1. 삼성전자 (005930) · 194,000원 · +1.20% · 시총 1,134조 1,780억원
2. SK하이닉스 (000660) · 1,290,000원 · +4.28% · 시총 911조 7,708억원
3. 삼성전자우 (005935) · 158,600원 · +1.73% · 시총 127조 2,561억원
4. SK스퀘어 (402340) · 810,000원 · +5.19% · 시총 106조 8,584억원
5. LG에너지솔루션 (373220) · 323,500원 · +0.78% · 시총 75조 6,990억원
6. 삼성전기 (009150) · 958,000원 · +4.70% · 시총 71조 5,566억원
7. 삼성바이오로직스 (207940) · 1,304,000원 · -2.69% · 시총 63조 3,235억원
8. 현대차 (005380) · 279,000원 · -1.06% · 시총 56조 7,672억원
9. 삼성생명 (032830) · 276,500원 · +5.74% · 시총 55조 3,000억원
10. KB금융 (105560) · 149,300원 · +2.68% · 시총 52조 9,549억원

유의점
- 장중 값이다(market_status OPEN). 종가가 아니다.
- 출처는 도구 응답의 source 필드가 가리키는 Korea Exchange(KOSPI/KOSDAQ) 시세 데이터다.

### 근거로 쓴 응답 발췌

```
{"market":"KOSPI","page":1,"count":10,"results":[{"rank":1,"code":"005930","name_ko":"삼성전자","price":194000,"change_pct":1.2,"volume":13531121,"market_cap_text":"1,134조 1,780억원","market_status":"OPEN","as_of":"2026-12-01T14:12:23+09:00"},{"rank":2,"code":"000660","name_ko":"SK하이닉스","price":1290000,"change_pct":4.28,"volume":3720214,"market_cap_text":"911조 7,708억원","market_status":"OPEN","as_of":"2026-12-01T14:12:23+09:00"},{"rank":3,"code":"005935","name_ko":"삼성전자우","price":158600,"change_pct":1.73,"volume":2478249,"market_cap_text":"127조 2,561억원","market_status":"OPEN","as_of":"2026-12-01T14:12:22+09:00"},{"rank":4,"code":"402340","name_ko":"SK스퀘어","price":810000,"change_pct":5.19,"volume":461521,"market_cap_text":"106조 8,584억원","market_status":"OPEN","as_of":"2026-12-01T14:12:22+09:00"},{"rank":5,"code":"373220","name_ko":"LG에너지솔루션","price":323500,"change_pct":0.78,"volume":156844,"market_cap_text":"75조 6,990억원","market_status":"OPEN","as_of":"2026-12-01T14:12:21+09:00"},{"rank":6,"code":"009150","name_ko":"삼성전기","price":958000,"change_pct":4.7,"volume":851296,"market_cap_text":"71조 5,566억원","market_status":"OPEN","as_of":"2026-12-01T14:12:25+09:00"},{"rank":7,"code":"207940","name_ko":"삼성바이오로직스","price":1304000,"change_pct":-2.69,"volume":63544,"market_cap_text":"63조 3,235억원","market_status":"OPEN","as_of":"2026-12-01T14:12:25+09:00"},{"rank":8,"code":"005380","name_ko":"현대차","price":279000,"change_pct":-1.06,"volume":346092,"market_cap_text":"56조 7,672억원","market_status":"OPEN","as_of":"2026-12-01T14:12:24+09:00"},{"rank":9,"code":"032830","name_ko":"삼성생명","price":276500,"change_pct":5.74,"volume":216028,"market_cap_text":"55조 3,000억원","market_status":"OPEN","as_of":"2026-12-01T14:12:24+09:00"},{"rank":10,"code":"105560","name_ko":"KB금융","price":149300,"change_pct":2.68,"volume":675685,"market_cap_text":"52조 9,549억원","market_status":"OPEN","as_of":"2026-12-01T14:12:22+09:00"}],"source":"Korea Exchange (KOSPI/KOSDAQ) market data","data_as_of":"2026-12-01T14:12:23+09:00"}
```
