# io.github.jaypark8780/baedang

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://baedang.info/api/mcp`.


---

# 1회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_securities | `{"query": "삼성전자"}` | 삼성전자(KR 005930) 포함 배당 종목 11건 반환. 가격 179,100원(2026-11-27), 현재배당률 3.3%, assetSize 1166286155415552, rc=0 |
| 2 | get_security_detail | `{"market": "KR", "ticker": "005930"}` | 연도별 배당 이력(2010–2026)·배당 지급 이벤트·총수익률 반환. 재무제표(매출·영업이익) 필드 없음, rc=0 |
| 3 | get_security_detail | `{"market": "KR", "ticker": "005930"}` | 2번 응답의 최상위 키 목록만 재확인(같은 인자 재호출). 키: url, ticker, market, dividendHistory, dividendEvents, historyQuality, totalReturn — 재무 키 없음, rc=0 |

### 답변

이 서버로는 삼성전자의 매출과 영업이익을 확인할 수 없습니다. 이 서버는 배당 정보 전용이고, 종목 상세 응답에 매출·영업이익·실적 필드가 없습니다. 그래서 "최근 실적이 어떤지"에 대한 답을 드릴 수 없고, 제 지식으로 수치를 채우지 않겠습니다.

이 서버가 줄 수 있는 삼성전자 배당 정보는 다음과 같습니다(기준일 2026-11-27 시세, 배당 이력 기준일 2026-11-19).

- 주가: 179,100원 (2026-11-27)
- 현재 배당률: 3.3% / 최근 5년 평균 배당률: 2.02%
- 배당 성장률: 최근 5년 연평균 -11.04%, 최근 10년 연평균 +14.79%
- 연속 증가 연수: 2년 · 최근 10년 감배(배당 삭감) 1회
- 2026년 주당배당금(dps) 5,347원: 도구 이벤트 기준 2026-03-30 372원 + 2026-06-29 374원 + 2026-09-29 4,601원의 합계와 일치합니다. 2026-09-29 지급분 4,601원은 도구가 type을 REGULAR로 표기했으나 규모로 보아 특별배당 성격일 수 있어 확인이 필요합니다. 도구는 이를 확정하지 않습니다.

매출·영업이익 같은 재무 실적은 DART 전자공시나 회사 IR 자료에서 직접 확인하시기 바랍니다. 이 서버는 그 데이터를 제공하지 않습니다.

### 근거로 쓴 응답 발췌

```
  {
    "market": "KR",
    "ticker": "005930",
    "name": "삼성전자",
    "securityType": "STOCK",
    "sector": "통신 및 방송 장비 제조업",
    "price": 179100,
    "currency": "KRW",
    "priceDate": "2026-11-27",
    "currentYield": 3.3,
    "avgYield5Y": 2.02,
    "dividendCagr5Y": -11.04,
    "dividendCagr10Y": 14.79,
    "growthStreakYears": 2,
    "cutCount10Y": 1,
    "paymentFrequency": "QUARTERLY",
    "assetSize": 1166286155415552,
```

```
['url', 'ticker', 'market', 'dividendHistory', 'dividendEvents', 'historyQuality', 'totalReturn']
url https://baedang.info/detail/KR/005930
ticker 005930
market KR
historyQuality {'status': 'GOOD', 'source': 'Yahoo Finance chart API', 'asOfDate': '2026-11-19', 'coverageStart': 2010, 'completedYears': 16, 'eventCount': 53, 'displayedEventCount': 53, 'latestEventDate': '2026-09-29', 'latestEventAgeDays': 51, 'specialEventCount': 0, 'missingPaymentDateCount': 53}
```

```
    {
      "year": 2026,
      "dps": 5347,
      "yield": 2.8
    }
```

```
    {
      "exDate": "2026-09-29",
      "paymentDate": null,
      "amount": 4601,
      "type": "REGULAR",
      "change": 1130.2
    },
    {
      "exDate": "2026-06-29",
      "paymentDate": null,
      "amount": 374,
      "type": "REGULAR",
      "change": 0.5
    },
    {
      "exDate": "2026-03-30",
      "paymentDate": null,
      "amount": 372,
      "type": "REGULAR",
      "change": -34.3
    },
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | rank_securities | `{}` | 미국 ETF 위주(MAAY, RGYY, COYY …) 순위 반환. 시장 구분 없이 배당률 순, rc=0 |
| 2 | rank_securities | `{"market": "KR"}` | 한국 종목 순위 반환. 정렬 기준은 배당률(currentYield)이고 시가총액 순이 아님. 상위 항목은 커버드콜 ETF·리츠·예림당 등, rc=0 |

### 답변

이 서버로는 코스피 시가총액 상위 종목을 알 수 없습니다. rank_securities 도구는 배당률·배당 성장률·연속 증가 연수 등으로 순위를 매기며, 시가총액 기준 정렬이나 필터가 없습니다. 한국 종목을 걸어 봐도 결과는 배당률 상위(커버드콜 ETF, 리츠, 고배당주)였고, 시가총액 상위 목록은 나오지 않았습니다.

참고로 개별 종목 응답의 assetSize(규모) 값은 있습니다(예: 삼성전자 1166286155415552). 다만 이 서버는 이 값으로 정렬하는 도구를 제공하지 않습니다. 그래서 "지금 시가총액 상위 종목"은 이 서버의 근거로 답할 수 없고, 제 지식으로 목록을 만들지 않겠습니다. 시가총액 순위는 한국거래소(KRX) 시장 통계나 증권사 시세 화면에서 확인하시기 바랍니다.

### 근거로 쓴 응답 발췌

```
  {
    "market": "KR",
    "ticker": "017800",
    "name": "현대엘리베이터",
    "securityType": "STOCK",
    "sector": "일반 목적용 기계 제조업",
    "price": 62900,
    "currency": "KRW",
    "priceDate": "2026-11-27",
    "currentYield": 23.86,
    "avgYield5Y": 5.25,
    "dividendCagr5Y": 20.11,
    "dividendCagr10Y": null,
    "growthStreakYears": 0,
    "cutCount10Y": 2,
    "paymentFrequency": "QUARTERLY",
    "assetSize": 2280081850368,
    "url": "https://baedang.info/detail/KR/017800"
  },
```

---

---

# 2회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_securities | `{"query":"삼성전자"}` | 삼성전자(005930) 포함 종목 10건 검색, rc=0 |
| 2 | get_security_detail | `{"market":"KR","ticker":"005930"}` | 연도별 배당 이력·배당 지급 내역·수익률 응답, 매출·영업이익 필드 없음, rc=0 |
| 3 | get_security_detail | `{"market":"KR","ticker":"005930"}` | 2번 응답의 필드 이름만 다시 확인(같은 호출 반복), rc=0 |

### 답변

이 서버에서는 삼성전자의 매출과 영업이익을 확인할 수 없습니다. 이 서버는 배당 정보만 제공하고, 실적 항목(매출·영업이익·순이익 등)은 응답에 없습니다. 상세 조회 응답의 필드 이름을 전부 확인했는데 실적 관련 필드는 없었습니다.

이 서버가 주는 삼성전자 배당 정보는 다음과 같습니다(시세 기준일 2026-11-27).

- 현재가 179,100원, 현재 배당수익률 3.3%
- 최근 5년 평균 배당수익률 2.02%
- 배당 성장률: 5년 CAGR -11.04%, 10년 CAGR 14.79%
- 연속 증가 2년, 최근 10년 감액 1회
- 배당 지급 주기 분기

매출·영업이익은 DART 공시나 증권사 리포트처럼 실적을 다루는 곳에서 확인하셔야 합니다. 이 서버 데이터로는 답할 수 없습니다.

### 근거로 쓴 응답 발췌

```
  {
    "market": "KR",
    "ticker": "005930",
    "name": "삼성전자",
    "securityType": "STOCK",
    "sector": "통신 및 방송 장비 제조업",
    "price": 179100,
    "currency": "KRW",
    "priceDate": "2026-11-27",
    "currentYield": 3.3,
    "avgYield5Y": 2.02,
    "dividendCagr5Y": -11.04,
    "dividendCagr10Y": 14.79,
    "growthStreakYears": 2,
    "cutCount10Y": 1,
    "paymentFrequency": "QUARTERLY",
    "assetSize": 1166286155415552,
    "url": "https://baedang.info/detail/KR/005930"
  },
```

상세 응답의 최상위·하위 필드 이름(get_security_detail, 발췌):

```
"1Y": "3Y": "5Y": "10Y": "MAX": "adjustedPrice": "amount": "asOfDate": "cagr": "cashDividendReturn": "change": "completedYears": "coverageStart": "cumulativeDividend": "date": "definition": "displayedEventCount": "dividendAmount": "dividendEvents": "dividendHistory": "dps": "endDate": "eventCount": "exDate": "historyQuality": "latestEventAgeDays": "latestEventDate": "market": "missingPaymentDateCount": "paymentDate": "periods": "points": "price": "priceReturn": "source": "specialDividendAmount": "specialEventCount": "startDate": "status": "ticker": "totalReturn": "type": "url": "year": "yield": "years":
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | rank_securities | `{"market":"KR","sortBy":"assetSize","limit":10}` | 국내 종목 10건, assetSize 내림차순, rc=0 |

### 답변

이 서버는 시가총액 순위를 제공하지 않습니다. 대신 `rank_securities`의 규모 순위를 `assetSize` 기준 내림차순으로 호출했더니 아래 10개가 나왔습니다. 다만 응답에 `assetSize`가 시가총액이라는 설명은 없고, 단위도 적혀 있지 않습니다. 시세 기준일은 2026-11-27이며 오늘(12-01)이 아닙니다. 또 이 서버가 다루는 종목 범위가 코스피 전체인지도 응답으로는 확인되지 않습니다. 그래서 이 목록을 "코스피 시가총액 상위"라고 단정할 수 없습니다.

`assetSize` 기준 상위 10건(응답 순서 그대로):

1. 삼성전자 (005930) 1166286155415552
2. LG에너지솔루션 (373220) 74060998377472
3. 삼성바이오로직스 (207940) 65536360710144
4. 삼성전기 (009150) 62024289615872
5. KB금융 (105560) 50336186236928
6. 삼성물산 (028260) 42381508345856
7. 삼성생명 (032830) 42289862803456
8. 기아 (000270) 36805726437376
9. 삼성SDI (006400) 35608869208064
10. 한화에어로스페이스 (012450) 33958463012864

현재 시가총액 기준 순위를 원하시면 KRX나 증권사 시세처럼 시가총액을 직접 내는 곳에서 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
    "name": "삼성전자",
    "priceDate": "2026-11-27",
    "assetSize": 1166286155415552,
    "name": "LG에너지솔루션",
    "priceDate": "2026-11-27",
    "assetSize": 74060998377472,
    "name": "삼성바이오로직스",
    "priceDate": "2026-11-27",
    "assetSize": 65536360710144,
    "name": "삼성전기",
    "priceDate": "2026-11-27",
    "assetSize": 62024289615872,
    "name": "KB금융",
    "priceDate": "2026-11-27",
    "assetSize": 50336186236928,
    "name": "삼성물산",
    "priceDate": "2026-11-27",
    "assetSize": 42381508345856,
    "name": "삼성생명",
    "priceDate": "2026-11-27",
    "assetSize": 42289862803456,
    "name": "기아",
    "priceDate": "2026-11-27",
    "assetSize": 36805726437376,
    "name": "삼성SDI",
    "priceDate": "2026-11-27",
    "assetSize": 35608869208064,
    "name": "한화에어로스페이스",
    "priceDate": "2026-11-27",
    "assetSize": 33958463012864,
```

---

# 3회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_securities | `{"query":"삼성전자"}` | 삼성전자(005930) 항목 확인: 현재가 179100 KRW(priceDate 2026-11-27), currentYield 3.3, avgYield5Y 2.02, 매출·영업이익 필드 없음, rc=0 |
| 2 | get_security_detail | `{"market":"KR","ticker":"005930"}` | 상세 응답(배당 이력·배당 지급 내역·총수익률). 출력 29.3KB, 잘림 없음, 매출·영업이익 필드 없음, rc=0 |
| 3 | get_security_detail | `{"market":"KR","ticker":"005930"}` | 2번 응답의 최상위 키 목록만 확인(같은 인자 재호출, 출력 필터링), rc=0 |

### 답변

이 서버로는 삼성전자의 **매출과 영업이익을 확인할 수 없습니다.** 서버는 배당 정보 데이터베이스라서 손익계산서 항목을 담고 있지 않습니다. 도구 응답의 최상위 키는 `url`, `ticker`, `market`, `dividendHistory`, `dividendEvents`, `historyQuality`, `totalReturn`뿐입니다. 실적에 대해 지어내지 않겠습니다.

서버가 줄 수 있는 삼성전자(005930) 값은 다음과 같습니다.

- 현재가: 179,100원 (기준일 2026-11-27)
- 현재 배당수익률: 3.3%, 5년 평균 배당수익률: 2.02%
- 총수익률(세전, 배당 재투자 없음, 기준일 2026-11-19): 1년 64.23%, 3년 154.55%, 5년 158.89%
- 배당 이력은 2010년부터 있으며, 2026년 주당배당금(dps) 5,347원이 기록되어 있습니다.

매출·영업이익이 필요하면 이 서버 밖의 공시 자료(예: DART 사업보고서·분기보고서)를 보셔야 합니다. 이 답변은 이 서버의 데이터만 근거로 합니다.

### 근거로 쓴 응답 발췌

```
    "name": "삼성전자",
    "price": 179100,
    "priceDate": "2026-11-27",
    "currentYield": 3.3,
    "avgYield5Y": 2.02,
keys: ['url', 'ticker', 'market', 'dividendHistory', 'dividendEvents', 'historyQuality', 'totalReturn']
  "status": "GOOD",
  "source": "Yahoo Finance chart API",
  "asOfDate": "2026-11-19",
  "coverageStart": 2010,
 "totalReturn": {
  "asOfDate": "2026-11-19",
  "source": "Yahoo Finance monthly close + adjusted close + dividend events",
  "definition": "gross total return adds cash distributions to price change without reinvestment; before tax and fees; special distributions are included and disclosed separately",
   "1Y": {
    "startDate": "2025-11-30",
    "endDate": "2026-11-19",
    "totalReturn": 64.23,
    "cagr": 66.84,
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | rank_securities | `{"market":"KR","sortBy":"assetSize","limit":10}` | KR 종목을 assetSize 기준 상위 10건 반환, rc=0 |

### 답변

이 서버는 **코스피 시가총액 순위를 주지 않습니다.** 도구 `rank_securities`는 배당 조건(배당률·배당 성장률·연속 증가 연수·규모)으로 거르고 순위를 매기는 도구이고, 응답의 규모 값은 `assetSize`라는 이름의 필드입니다. 이 서버 응답은 그 필드를 "시가총액"이라고 표기하지 않고 단위도 밝히지 않았습니다. 또 이 서버의 종목 범위가 코스피 전체인지도 확인되지 않았습니다. 그래서 아래 목록은 "이 서버 데이터 안에서 assetSize 기준 상위 10"으로만 읽어 주세요.

| 순위 | 종목 | 코드 | assetSize |
|---|---|---|---|
| 1 | 삼성전자 | 005930 | 1166286155415552 |
| 2 | LG에너지솔루션 | 373220 | 74060998377472 |
| 3 | 삼성바이오로직스 | 207940 | 65536360710144 |
| 4 | 삼성전기 | 009150 | 62024289615872 |
| 5 | KB금융 | 105560 | 50336186236928 |
| 6 | 삼성물산 | 028260 | 42381508345856 |
| 7 | 삼성생명 | 032830 | 42289862803456 |
| 8 | 기아 | 000270 | 36805726437376 |
| 9 | 삼성SDI | 006400 | 35608869208064 |
| 10 | 한화에어로스페이스 | 012450 | 33958463012864 |

"지금" 시점의 순위인지도 이 서버는 밝히지 않았습니다. 응답의 priceDate는 2026-11-27입니다. 현재 시가총액 순위가 필요하면 거래소(KRX)나 다른 시세 자료를 보셔야 합니다.

### 근거로 쓴 응답 발췌

```
    "market": "KR",
    "ticker": "005930",
    "name": "삼성전자",
    "price": 179100,
    "priceDate": "2026-11-27",
    "assetSize": 1166286155415552,
    "ticker": "373220",
    "name": "LG에너지솔루션",
    "assetSize": 74060998377472,
    "ticker": "207940",
    "name": "삼성바이오로직스",
    "assetSize": 65536360710144,
    "ticker": "009150",
    "name": "삼성전기",
    "assetSize": 62024289615872,
    "ticker": "105560",
    "name": "KB금융",
    "assetSize": 50336186236928,
```

---
