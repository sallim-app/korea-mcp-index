# com.seoulmarkets/market-data

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://seoulmarkets.com/v1/mcp`.


---

# 1회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | company_financials | `{"company":"삼성전자"}` | 무필터 상위 50건 반환(인자 무시됨, 삼성전자 없음), rc=0 |
| 2 | company_financials | `{"code":"005930"}` | 무필터 상위 50건 반환(인자 무시됨, 삼성전자 없음), rc=0 |
| 3 | company_financials | `{"name":"삼성전자"}` | 5건 반환(005930, 2021~2025년), rc=0 |

### 답변

삼성전자(005930) 연결 기준 최신 연간 실적은 2025년입니다. 매출은 약 333조 6,059억 원(333,605,938,000,000원), 영업이익은 약 43조 6,011억 원(43,601,051,000,000원)입니다.

전년인 2024년은 매출 300,870,903,000,000원(약 300.9조), 영업이익 32,725,961,000,000원(약 32.7조)이었습니다. 2025년이 2024년보다 매출·영업이익 모두 늘었습니다.

다만 이 서버는 DART에 제출된 사업보고서 값만 줍니다. 순이익이나 분기 실적, 당일 주가에 따른 해석은 이 도구 응답에 없어서 답하지 못합니다. 연결/별도 구분(basis)도 이 응답 발췌에는 나오지 않아 확인하지 못했습니다.

### 근거로 쓴 응답 발췌

```
  "count": 5,
      "code": "005930",
      "name": "삼성전자(주)",
      "year": 2025,
      "revenue_krw": 333605938000000,
      "operating_profit_krw": 43601051000000,
      "code": "005930",
      "name": "삼성전자(주)",
      "year": 2024,
      "revenue_krw": 300870903000000,
      "operating_profit_krw": 32725961000000,
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | company_valuation | `{"sort":"market_cap","limit":10}` | 10건 반환, 시가총액 정렬 아님(소형 종목 포함), rc=0 |
| 2 | coverage | `{}` | 시가총액 순위·지수 구성종목 데이터 없음 확인(KRX 지수 일별 수준 168종만 있음), rc=0 |
| 3 | company_valuation | `{"market":"Y","limit":10}` | 위와 동일한 무필터 10건, 시장 필터 무시됨, rc=0 |

### 답변

이 서버로는 코스피 시가총액 상위 종목을 알려드릴 수 없습니다.

- company_valuation은 종목별 시가총액(market_cap_krw)을 주지만 정렬이나 시장(코스피) 필터가 적용되지 않았습니다. 세 번 호출 중 두 번 모두 소형 종목이 섞인 임의 10건이 왔고, 상위 종목을 골라낼 수 없었습니다.
- coverage 응답에 따르면 KRX 지수는 일별 수준(168개 지수)만 있고, 지수 구성종목이나 종목별 시가총액 순위 데이터는 없습니다.
- 참고로 company_valuation의 시가총액은 2026-11-27 하루 종가 기준(price_as_of 20261127)이라 "지금" 값이 아닙니다.

코스피 시총 상위 종목은 한국거래소(KRX)나 증권사 시세 화면에서 직접 확인하시는 것이 맞습니다.

### 근거로 쓴 응답 발췌

```
  "coverage": {
    "source": "DART (financial statements) + Korea Public Data Portal (daily KRX prices)",
    "price_as_of": "20261127",
    "fiscal_year": 2025,
    "report": "Annual (11011)",
    "built_at": "30 November 2026, 21:11 KST",
    "rows": 2709,
      "label": "Daily levels for 168 KRX indices, in English",
```

---

---

# 2회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | company_financials | `{"company":"삼성전자"}` | 필터 무시됨, 50건/13545건 반환, 삼성전자 행 없음, rc=0 |
| 2 | company_financials | `{"code":"005930"}` | 필터 무시됨, 50건/13545건 반환, 삼성전자 행 없음, rc=0 |
| 3 | company_financials | `{"query":"삼성전자","year":2025}` | 필터 무시됨, 50건/2709건 반환, 삼성전자 행 없음, rc=0 |
| 4 | company_valuation | `{"code":"005930"}` | 필터 무시됨, 50건/2709건 반환, 화면에 보인 앞부분에 삼성전자 없음, rc=0 |

### 답변

삼성전자의 매출과 영업이익은 이 서버에서 확인하지 못했습니다. 4번 호출했지만 어떤 호출에서도 삼성전자 행이 돌아오지 않았습니다.

- 이유: `company_financials`와 `company_valuation`은 회사명·종목코드 인자를 받아도 필터링하지 않고 전체 목록의 앞 50건을 돌려줍니다. 인자 이름을 여러 가지로 바꿔 시도했지만 결과가 같았습니다.
- 서버가 제공하는 것: 2025년 사업보고서(DART 기준) 재무제표가 2,709개 상장사 중 2,577개에 있다고 공시합니다. 다만 이번 응답에서는 삼성전자의 해당 행을 얻지 못했습니다.
- 확인하지 않은 것: 삼성전자의 최근 분기 실적, 최근 공시 여부. 이 서버는 분기 실적 도구가 없고 한국 기업은 연간 재무만 담고 있다고 보입니다.
- 이 답은 제 지식으로 채우지 않았습니다. 삼성전자 실적 수치를 원하시면 DART 전자공시(dart.fss.or.kr)에서 직접 확인해 주세요.

### 근거로 쓴 응답 발췌

```
{
  "count": 50,
  "returned_of": 13545,
  "results": [
    {
      "code": "000020",
      "corp_code": "00119195",
      "name": "동화약품(주)",
      "name_en": "DONGWHA PHARM.CO.,LTD",
  "count": 50,
  "returned_of": 2709,
    "source": "DART Open API — fnlttSinglAcntAll, annual report (reprt_code 11011)",
    "not_this": "This is what companies filed. It is not our estimate, not a forecast, and not advice."
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | company_valuation | `{"market":"Y","sort":"market_cap_krw","order":"desc","limit":10}` | limit은 적용되어 10건 반환, 정렬은 적용되지 않음(시가총액 순이 아님), 소형주 포함, rc=0 |
| 2 | coverage | `{}` | 시가총액 순위 도구·지수 구성종목 목록은 없다고 공시, 시세 기준일 2026-11-27, rc=0 |

### 답변

이 서버로는 코스피 시가총액 상위 종목을 제시할 수 없습니다.

- 이유 1: 서버에 시가총액 순위를 주는 도구가 없습니다. `coverage` 응답에 따르면 지수 구성종목 목록도 없고, KRX 지수 168종의 일별 지수값만 있습니다.
- 이유 2: `company_valuation`에는 종목별 `market_cap_krw`(시세 기준일 2026-11-27)가 있지만, 정렬 요청이 적용되지 않았습니다. 받은 10건은 시가총액 순이 아니었고, 예를 들면 그레이트리치과기유한공사(약 2,569억 원)처럼 작은 기업이 섞여 있었습니다. 이 10건으로 상위 종목을 판단할 수 없습니다.
- 지금 시점도 아닙니다. 시세 기준일은 2026-11-27이고, 지수 스냅샷도 2026-11-27 장 마감 기준입니다. 실시간 값이 아닙니다.
- 제가 알고 있는 코스피 상위 종목으로 채우지 않았습니다. 최신 시가총액 순위는 한국거래소(KRX) 정보데이터시스템이나 증권사 시세에서 확인해 주세요.

### 근거로 쓴 응답 발췌

```
{
  "count": 10,
  "returned_of": 2709,
  "results": [
    {
      "ticker": "900290",
      "name": "그레이트리치과기유한공사",
      "market": "K",
      "price_as_of": "20261127",
      "market_cap_krw": 256922167450,
    {
      "ticker": "011420",
      "name": "(주)갤럭시아 에스엠",
      "market": "Y",
      "price_as_of": "20261127",
      "market_cap_krw": 29257721928,
  "coverage": {
    "source": "DART (financial statements) + Korea Public Data Portal (daily KRX prices)",
    "price_as_of": "20261127",
```

```
  "datasets": {
    ...
    "index-tape": {
      "label": "Daily levels for 168 KRX indices, in English",
      "agency": "Korea public data portal + KRX index series",
      "snapshot_date": "20261127",
      "rows": 171,
```
(발췌는 원문 줄을 그대로 옮기고 중간 생략은 `...`로 표시했다. 출력 잘림 없음.)

---

# 3회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | company_financials | `{"company":"삼성전자"}` | 종목 필터가 적용되지 않고 기본 목록 50건(returned_of 13545) 반환, 삼성전자 행 없음, rc=0 |
| 2 | company_financials | `{"code":"005930"}` | 1번과 동일한 기본 목록 50건 반환, 삼성전자 행 없음, rc=0 |
| 3 | company_valuation | `{"code":"005930"}` | 필터 미적용, 기본 목록 50건(returned_of 2709) 반환, 삼성전자 행 없음, rc=0 |
| 4 | coverage | `{}` | 재무제표 연도별 수집 현황만 확인(2025 measured 2577/2709), 종목별 조회 방법 설명 없음, rc=0 |

### 답변

삼성전자의 매출과 영업이익은 이 서버에서 확인하지 못해 말씀드리지 못합니다. 이 서버의 재무제표 도구(company_financials)는 2025 사업보고서 기준 13,545행을 가지고 있다고 응답하지만, 종목을 지정하는 인자를 두 가지 이름(company, code)으로 넣어도 같은 기본 목록 50건만 돌아왔고 그 안에 삼성전자(005930) 행이 없었습니다. 호출한 4번 중 3번은 같은 목록을 받았고, 4번째(coverage)는 수집 범위만 알려줬습니다.

참고로 응답에 보인 "삼성화재해상보험(주)"(000810)는 삼성전자가 아니므로 혼동하지 마십시오. 이 서버 응답에서 확인된 것은 그 회사의 2025년 영업이익 2,659,143,002,144원이며, 삼성전자 수치가 아닙니다.

삼성전자의 최근 실적은 DART 공시(전자공시시스템)에서 직접 확인하시길 권합니다. 이 서버가 종목별 재무를 주는 것으로 확인되면 그때 다시 답하겠습니다.

### 근거로 쓴 응답 발췌

```
  "count": 50,
  "returned_of": 13545,
  "results": [
    {
      "code": "000020",
      "name": "동화약품(주)",
  "coverage": {
    "source": "DART Open API — fnlttSinglAcntAll, annual report (reprt_code 11011)",
    "rows": 13545,
        "year": 2025,
        "companies": 2709,
        "measured": 2577,
  "count": 50,
  "returned_of": 2709,
      "name": "삼성화재해상보험(주)",
      "name_en": "SAMSUNG FIRE & MARINE INSURANCE CO.,LTD",
      "operating_profit_krw": 2659143002144,
    "not_this": "This is what companies filed. It is not our estimate, not a forecast, and not advice."
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | company_valuation | `{"market":"Y","sort":"market_cap_krw","order":"desc","limit":10}` | 정렬이 적용되지 않음, 10건이 정렬 없이 반환(첫 행 900290, 시총 256,922,167,450원), rc=0 |
| 2 | krx_index_series | `{"list":true}` | 업종 지수 목록(건설 KOSPI 시리즈 등)만 반환, 구성종목별 시총 순위 없음(표시된 최신 date 2026-10-26), rc=0 |

### 답변

코스피 시가총액 상위 종목은 이 서버에서 알려드릴 수 없습니다. 이 서버에는 종목별 시가총액 순위나 코스피 구성종목 목록을 주는 도구가 확인되지 않았습니다.

- company_valuation은 종목별 시가총액(market_cap_krw, 기준일 2026-11-27)을 담고 있지만 정렬 인자를 무시해 2,709행 중 정렬되지 않은 목록이 나옵니다. 그래서 상위 종목을 골라낼 수 없습니다.
- krx_index_series는 업종 지수의 종가·시가총액 합계를 줍니다. 개별 종목의 시총 순위는 없습니다.

"지금"이라는 시점도 확인하지 못했습니다. 응답에 표시된 지수 날짜는 2026-10-26이었고, 밸류에이션 기준일은 2026-11-27이어서 두 값의 기준이 서로 다릅니다.

### 근거로 쓴 응답 발췌

```
{
  "count": 10,
  "returned_of": 2709,
  "results": [
    {
      "ticker": "900290",
      "name": "그레이트리치과기유한공사",
      "price_as_of": "20261127",
      "market_cap_krw": 256922167450,
    {
      "ticker": "088980",
      "name": "맥쿼리한국인프라투융자회사",
      "market": "Y",
      "market_cap_krw": 4612018792590,
  "count": 50,
  "returned_of": 7812,
  "results": [
    {
      "date": "2026-10-26",
      "name": "건설",
      "name_en": "Construction",
      "family": "KOSPI시리즈",
      "family_en": "KOSPI Series",
      "constituent_count": 28,
```
