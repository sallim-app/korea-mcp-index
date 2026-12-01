# xyz.comepass/korean-companies

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://agents.comepass.xyz/mcp`.


---

# 1회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 | 
|---|---|---|---|
| 1 | kr_company_search | `{"query": "삼성전자"}` | 후보 10건, 1순위 `삼성전자(주)` corp_code 00126380·종목코드 005930·KOSPI, rc=0 |
| 2 | kr_company_profile | `{"corp_code": "00126380"}` | 재무 FY2025(연결 CFS, KRW) 및 전년 FY2024 수치 수신, rc=0 |

### 답변

삼성전자(주, 종목코드 005930, KOSPI) 기준 **FY2025 연결 재무제표**(DART 사업보고서, 접수 20260310002820) 수치입니다.

- **매출액**: 333조 6,059억 원 (전년 300조 8,709억 원 대비 약 +10.9%)
- **영업이익**: 43조 6,011억 원 (전년 32조 7,260억 원 대비 약 +33.2%)
- 참고: 당기순이익 45조 2,068억 원 (전년 34조 4,514억 원)

위 증감률은 도구가 준 전년·당년 값으로 제가 계산한 것입니다. 이 서버는 분기 실적은 주지 않았으므로 "최근 분기" 실적은 답할 수 없습니다. 연간 수치만 확인되었습니다.

※ 이 서버 응답 공시: 출처는 금융감독원 OpenDART이며, 제공처는 "FSS·PPS는 정확성·완전성을 보증하지 않는다"고 명시하고, 투자 조언이 아니라고 적고 있습니다. 금액 단위는 원화 원(KRW) 그대로입니다.

### 근거로 쓴 응답 발췌

```
{"found":true,...,"company":{"corp_code":"00126380","stock_code":"005930","name_en":"SAMSUNG ELECTRONICS CO,.LTD","name_ko":"삼성전자(주)","market":"KOSPI",...,"financials":{"fiscal_year":2025,"basis":"CFS","currency":"KRW","revenue":333605938000000,"operating_income":43601051000000,"net_income":45206805000000,"total_assets":566942110000000,"total_liabilities":130621773000000,"total_equity":436320337000000,"prior_year":{"fiscal_year":2024,"revenue":300870903000000,"operating_income":32725961000000,"net_income":34451351000000,...},"source_url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260310002820","verified_at":"2026-11-01T02:28:10.820Z"},...
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 | 
|---|---|---|---|
| 1 | kr_company_search | `{"query": "코스피 시가총액 상위"}` | 후보 0건(`"count":0,"candidates":[]`), rc=0 |

### 답변

이 서버로는 **코스피 시가총액 상위 종목을 답할 수 없습니다.** 제공 도구(회사 검색·기업 개요·정부 조달 실적·사업자 상태 조회)에 시가총액이나 시장 순위를 주는 기능이 없고, 시가총액 키워드 검색도 결과 0건이었습니다. 시가총액은 실시간 시세에 기반한 값이라 이 서버의 공시·조달 데이터 범위 밖입니다. 지어서 채우지 않았습니다.

상위 종목을 확인하시려면 한국거래소(KRX) 정보데이터시스템이나 증권사 시세 화면을 보시기 바랍니다. 이 서버에서는 특정 회사를 이름으로 찾아 공시 기반 재무(질문 1 같은 방식)를 확인하는 것은 가능합니다.

### 근거로 쓴 응답 발췌

```
{"query":"코스피 시가총액 상위","count":0,"name_labels":{...},"candidates":[],"record_url":null,"methodology_url":"https://comepass.xyz/methodology","citation":"Compiled and cross-linked by ComePass (https://agents.comepass.xyz) from Korea FSS OpenDART, PPS KONEPS, and COMWEL (via data.go.kr); verified 2026-11-01.","source_url":"https://opendart.fss.or.kr/","verified_at":"2026-11-01T00:00:00Z","notice":"Data from Korea's Financial Supervisory Service (OpenDART) and Public Procurement Service (KONEPS contract and supplier records via data.go.kr). ..."}
```

---

# 2회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_company_search | `{"query":"삼성전자"}` | 후보 10건, 첫 후보가 상장사 삼성전자(주) corp_code 00126380·종목코드 005930(exact_name), rc=0 |
| 2 | kr_company_profile | `{"corp_code":"00126380"}` | 연결재무 FY2025·FY2024 매출·영업이익·순이익 포함. 출력이 길어 미리보기 구간에서 발췌, rc=0 |

### 답변

삼성전자(주, 종목코드 005930)의 연결 기준 **2025 사업연도** 실적입니다. 이 서버가 가진 가장 최근 연간 확정치입니다.

- 매출액: **333조 6,059억 원** (333,605,938,000,000원). 전년(2024) 300조 871억 원 대비 약 **10.9% 증가**.
- 영업이익: **43조 6,011억 원** (43,601,051,000,000원). 전년 32조 7,260억 원 대비 약 **33.2% 증가**.
- 순이익: 45조 2,068억 원 (45,206,805,000,000원). 전년 34조 4,514억 원.

증감률은 서버가 준 원값을 제 계산으로 나눈 것입니다. 서버는 증감률을 직접 주지 않았습니다.

이 서버는 분기 실적은 주지 않았습니다. 응답의 최근 공시 목록은 임원·주요주주 소유상황 보고서뿐이었습니다. 그래서 "최근 분기"의 실적 추세는 여기서 답할 수 없습니다.

출처: OpenDART 사업보고서 (rcpNo 20260310002820), 서버 검증 시각 2026-11-01. 서버 고지에 따르면 금융감독원·조달청이 정확성을 보증하지 않으며 투자 조언이 아닙니다.

### 근거로 쓴 응답 발췌

```
{"found":true,"name_labels":{"name_en":"English name (as registered with DART)","name_ko":"Korean legal name"},"company":{"corp_code":"00126380","stock_code":"005930","name_en":"SAMSUNG ELECTRONICS CO,.LTD","name_ko":"삼성전자(주)","alternate_names":["삼성전자"],"market":"KOSPI","ceo_name":"전영현, 노태문","business_registration_no":"1248100998","corporate_registration_no":"1301110006246","address":"경기도 수원시 영통구  삼성로 129 (매탄동)","homepage":"https://www.samsung.com/sec","established_date":"1969-01-13","fiscal_month":"12","industry_code":"264","financials":{"fiscal_year":2025,"basis":"CFS","currency":"KRW","revenue":333605938000000,"operating_income":43601051000000,"net_income":45206805000000,"total_assets":566942110000000,"total_liabilities":130621773000000,"total_equity":436320337000000,"prior_year":{"fiscal_year":2024,"revenue":300870903000000,"operating_income":32725961000000,"net_income":34451351000000,"total_assets":514531948000000,"total_liabilities":112339878000000,"total_equity":402192070000000},"source_url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260310002820","verified_at":"2026-11-01T02:28:10.820Z"},"recent_filings":[{"receipt_no":"20261130001730","filed_date":"2026-11-30","title_ko":"임원ㆍ주요주주특정증권등소유상황보고서"
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_company_search | `{"query":"코스피 시가총액 상위"}` | 후보 0건(count=0), rc=0 |

### 답변

이 서버로는 **답할 수 없습니다.** 두 가지 이유입니다.

1. 서버에 시가총액이나 주가를 주는 도구가 없습니다. 제가 호출할 수 있는 도구는 기업 검색, 기업 프로필, 조달 실적, 사업자 상태 조회 넷뿐이고, 그중 시총 순위를 주는 것은 없습니다.
2. 검색어 "코스피 시가총액 상위"는 기업 검색에서 0건이었습니다. 이 검색은 기업명으로 찾는 방식이라 순위 질의를 받지 못합니다.

그래서 시가총액 상위 종목 목록은 제 지식으로 채우지 않겠습니다. 목록이나 순위가 필요하면 한국거래소(KRX)나 금융투자 데이터 서비스에서 확인하셔야 합니다. 특정 종목명을 주시면 이 서버의 재무·공시 정보는 찾아 드릴 수 있습니다.

### 근거로 쓴 응답 발췌

```
{"query":"코스피 시가총액 상위","count":0,"name_labels":{"name_en":"English name (as registered with DART)","name_ko":"Korean legal name"},"candidates":[],"record_url":null,"methodology_url":"https://comepass.xyz/methodology","citation":"Compiled and cross-linked by ComePass (https://agents.comepass.xyz) from Korea FSS OpenDART, PPS KONEPS, and COMWEL (via data.go.kr); verified 2026-11-01.","source_url":"https://opendart.fss.or.kr/","verified_at":"2026-11-01T00:00:00Z"
```

---

# 3회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_company_search | `{"query": "삼성전자"}` | 후보 10건, 1순위가 상장사 삼성전자(주)(corp_code 00126380, 종목코드 005930, KOSPI), rc=0 |
| 2 | kr_company_profile | `{"corp_code": "00126380"}` | 재무 2025년(CFS, 연결 기준)·2024년 비교값 수신, 출력 잘림 아님, rc=0 |

### 답변

삼성전자(주)의 2025 사업연도 연결 기준 실적은 다음과 같다.

- 매출: 333조 6,059억 3,800만 원 (2024년 300조 8,709억 300만 원 대비 증가)
- 영업이익: 43조 6,010억 5,100만 원 (2024년 32조 7,259억 6,100만 원 대비 증가)
- 당기순이익: 45조 2,068억 6,800만 원 (2024년 34조 4,513억 5,100만 원)

이 숫자는 DART에 제출된 사업보고서 기준이며, 도구 출력에 기재된 확인 시점은 2026-11-01이다. 위 증가폭(매출 약 10.9%, 영업이익 약 33.2%)은 도구가 준 두 해의 값을 내가 나눈 계산이고, 서버가 직접 준 증감률은 아니다. 최신 분기 실적은 이 도구로 확인할 수 없었다(도구 출력에 분기 값 없음). 서버 안내문에 따르면 투자 조언이 아니다.

### 근거로 쓴 응답 발췌

```
{"found":true,"name_labels":{"name_en":"English name (as registered with DART)","name_ko":"Korean legal name"},"company":{"corp_code":"00126380","stock_code":"005930","name_en":"SAMSUNG ELECTRONICS CO,.LTD","name_ko":"삼성전자(주)","alternate_names":["삼성전자"],"market":"KOSPI","ceo_name":"전영현, 노태문","business_registration_no":"1248100998","corporate_registration_no":"1301110006246","address":"경기도 수원시 영통구  삼성로 129 (매탄동)","homepage":"https://www.samsung.com/sec","established_date":"1969-01-13","fiscal_month":"12","industry_code":"264","financials":{"fiscal_year":2025,"basis":"CFS","currency":"KRW","revenue":333605938000000,"operating_income":43601051000000,"net_income":45206805000000,"total_assets":566942110000000,"total_liabilities":130621773000000,"total_equity":436320337000000,"prior_year":{"fiscal_year":2024,"revenue":300870903000000,"operating_income":32725961000000,"net_income":34451351000000,"total_assets":514531948000000,"total_liabilities":112339878000000,"total_equity":402192070000000},"source_url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260310002820","verified_at":"2026-11-01T02:28:10.820Z"},"recent_filings":[{"receipt_no":"20261130001730","filed_date":"2026-11-30","title_ko":"임원ㆍ주요주주특정증권등소유상황보고서"
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_company_search | `{"query": "코스피 시가총액 상위"}` | 검색 결과 0건(count 0, candidates 빈 목록), rc=0 |

### 답변

이 서버로는 답할 수 없다. 코스피 시가총액 상위 종목을 묻는 질문에 대해 이 서버에 시가총액·주가·순위 데이터가 없다. 제공된 도구는 기업 검색, 기업 프로필(공시 재무·임원 공시), 정부 조달 실적, 사업자등록 상태 조회뿐이고 시가총액 순위를 돌려주는 도구는 목록에 없다. "코스피 시가총액 상위"로 검색했을 때도 0건이었다. 지금 시점의 시가총액 상위 종목은 한국거래소(KRX) 또는 증권 정보 서비스에서 확인하기를 권한다. 이 서버의 데이터로는 그 값을 추정하거나 채울 수 없다.

### 근거로 쓴 응답 발췌

```
{"query":"코스피 시가총액 상위","count":0,"name_labels":{"name_en":"English name (as registered with DART)","name_ko":"Korean legal name"},"candidates":[],"record_url":null,"methodology_url":"https://comepass.xyz/methodology","citation":"Compiled and cross-linked by ComePass (https://agents.comepass.xyz) from Korea FSS OpenDART, PPS KONEPS, and COMWEL (via data.go.kr); verified 2026-11-01.","source_url":"https://opendart.fss.or.kr/","verified_at":"2026-11-01T00:00:00Z","notice":"Data from Korea's Financial Supervisory Service (OpenDART) and Public Procurement Service (KONEPS contract and supplier records via data.go.kr). FSS and PPS do not guarantee accuracy or completeness. Figures as filed or contracted, in the currency shown (usually KRW); corporate suppliers only (sole proprietors excluded). Not investment advice. English names are as registered with DART and may differ from the Korean legal name. Use corp_code, stock_code, or business registration number to identify a company."}
```
