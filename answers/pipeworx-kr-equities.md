# io.github.pipeworx-io/kr-equities

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://gateway.pipeworx.io/kr-equities/mcp`.


---

# 1회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_search_stocks | `{"query":"삼성전자"}` | 005930 삼성전자(KOSPI) 확인, rc=0 |
| 2 | kr_quote | `{"code":"005930"}` | 현재가·시가총액·PER/PBR/EPS 등 시세 응답, 매출·영업이익 없음, rc=0 |
| 3 | ask_pipeworx | `{"question":"삼성전자 최근 실적 매출 영업이익"}` | 라우터가 dart_search_filings를 골라 공시 목록 2건만 반환(본문 수치 없음), rc=0 |

### 답변

이 서버로는 삼성전자의 매출과 영업이익 수치를 가져올 수 없었습니다. 제가 가진 지식으로 채우지 않았습니다.

- 서버가 준 것은 시세와 밸류에이션입니다. 2026-12-01 14:04:18 KST 기준 현재가 195,300원(전일 대비 +3,600원, +1.88%), 시가총액 1,141조 7,782억원, PER 6.14, PBR 2.1, EPS 31,809원, 배당수익률 3.09%입니다.
- 실적 관련으로는 DART 공시 목록 2건만 확인됐습니다. 분기보고서(2026.09, 접수 2026-11-16)와 반기보고서(2026.06, 접수 2026-08-14)입니다. 목록에는 제목과 링크만 있고 매출·영업이익 숫자는 없습니다.
- 이유: 이 서버의 도구 중 재무제표 수치를 주는 국내 기업용 도구를 찾지 못했습니다. 공시 본문을 열어 수치를 뽑는 도구는 호출하지 않았습니다. 확인하시려면 위 DART 링크에서 직접 보시면 됩니다.

### 근거로 쓴 응답 발췌

```
{"code":"005930","name_ko":"삼성전자","market":"KOSPI","is_etf":false,"currency":"KRW","price":195300,"change":3600,"change_pct":1.88,"previous_close":191700,"open":192300,"high":198700,"low":189200,"volume":22794423,"trading_value_krw_text":"4조 4,315억","market_cap_krw_text":"1,141조 7,782억","high_52w":380000,"low_52w":100800,"per":6.14,"pbr":2.1,"eps_krw":31809,"bps_krw":92903,"dividend_yield_pct":3.09,"dividend_per_share_krw":5913,"foreign_ownership_pct":46,"market_status":"OPEN","trading_status":"TRADING","as_of":"2026-12-01T14:04:18+09:00","source":"Korea Exchange (KOSPI/KOSDAQ) market data"}
{"answer_method":{"method":"data_source","pack":"dart-kr"},"arguments_filled":{"corp_code":"00126380","bgn_de":"20260801","end_de":"20261201","pblntf_ty":"A"},"tool_selected":"dart_search_filings"}
{"count":2,"page_no":1,"page_count":10,"total_count":2,"total_page":1,"filings":[{"rcept_no":"20261116001482","rcept_dt":"20261116","corp_code":"00126380","corp_name":"삼성전자","stock_code":"005930","report_name":"분기보고서 (2026.09)","filer_name":"삼성전자","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261116001482"},{"rcept_no":"20260814003699","rcept_dt":"20260814","corp_code":"00126380","corp_name":"삼성전자","stock_code":"005930","report_name":"반기보고서 (2026.06)","filer_name":"삼성전자","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260814003699"}]}
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_top_by_market_cap | `{"market":"KOSPI"}` | KOSPI 시가총액 상위 10종목 반환, rc=0 |

### 답변

2026-12-01 14:04 KST 기준 코스피 시가총액 상위 10종목입니다(장중 시세).

1. 삼성전자 (005930) · 195,300원 · +1.88% · 시총 1,141조 7,782억원
2. SK하이닉스 (000660) · 1,299,500원 · +5.05% · 시총 918조 4,854억원
3. 삼성전자우 (005935) · 159,400원 · +2.25% · 시총 127조 8,980억원
4. SK스퀘어 (402340) · 814,000원 · +5.71% · 시총 107조 3,861억원
5. LG에너지솔루션 (373220) · 323,500원 · +0.78% · 시총 75조 6,990억원
6. 삼성전기 (009150) · 967,000원 · +5.68% · 시총 72조 2,288억원
7. 삼성바이오로직스 (207940) · 1,303,000원 · -2.76% · 시총 63조 2,749억원
8. 현대차 (005380) · 279,000원 · -1.06% · 시총 56조 7,672억원
9. 삼성생명 (032830) · 276,000원 · +5.54% · 시총 55조 2,000억원
10. KB금융 (105560) · 149,200원 · +2.61% · 시총 52조 9,194억원

시세 기준 시각은 종목별로 14:04:20~14:04:25 KST입니다. 이 서버는 장중 값을 주므로 종가가 아닙니다.

### 근거로 쓴 응답 발췌

```
{"market":"KOSPI","page":1,"count":10,"results":[{"rank":1,"code":"005930","name_ko":"삼성전자","price":195300,"change_pct":1.88,"volume":13354539,"market_cap_text":"1,141조 7,782억원","market_status":"OPEN","as_of":"2026-12-01T14:04:23+09:00"},{"rank":2,"code":"000660","name_ko":"SK하이닉스","price":1299500,"change_pct":5.05,"volume":3658265,"market_cap_text":"918조 4,854억원","market_status":"OPEN","as_of":"2026-12-01T14:04:23+09:00"},{"rank":3,"code":"005935","name_ko":"삼성전자우","price":159400,"change_pct":2.25,"volume":2453741,"market_cap_text":"127조 8,980억원","market_status":"OPEN","as_of":"2026-12-01T14:04:21+09:00"},{"rank":4,"code":"402340","name_ko":"SK스퀘어","price":814000,"change_pct":5.71,"volume":452538,"market_cap_text":"107조 3,861억원","market_status":"OPEN","as_of":"2026-12-01T14:04:22+09:00"},{"rank":5,"code":"373220","name_ko":"LG에너지솔루션","price":323500,"change_pct":0.78,"volume":152846,"market_cap_text":"75조 6,990억원","market_status":"OPEN","as_of":"2026-12-01T14:04:20+09:00"},{"rank":6,"code":"009150","name_ko":"삼성전기","price":967000,"change_pct":5.68,"volume":840241,"market_cap_text":"72조 2,288억원","market_status":"OPEN","as_of":"2026-12-01T14:04:25+09:00"},{"rank":7,"code":"207940","name_ko":"삼성바이오로직스","price":1303000,"change_pct":-2.76,"volume":60962,"market_cap_text":"63조 2,749억원","market_status":"OPEN","as_of":"2026-12-01T14:04:24+09:00"},{"rank":8,"code":"005380","name_ko":"현대차","price":279000,"change_pct":-1.06,"volume":344189,"market_cap_text":"56조 7,672억원","market_status":"OPEN","as_of":"2026-12-01T14:04:24+09:00"},{"rank":9,"code":"032830","name_ko":"삼성생명","price":276000,"change_pct":5.54,"volume":209779,"market_cap_text":"55조 2,000억원","market_status":"OPEN","as_of":"2026-12-01T14:04:23+09:00"},{"rank":10,"code":"105560","name_ko":"KB금융","price":149200,"change_pct":2.61,"volume":664868,"market_cap_text":"52조 9,194억원","market_status":"OPEN","as_of":"2026-12-01T14:04:22+09:00"}],"source":"Korea Exchange (KOSPI/KOSDAQ) market data","data_as_of":"2026-12-01T14:04:23+09:00"}
```

---

# 2회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_search_stocks | `{"query":"삼성전자"}` | 005930 삼성전자(KOSPI) 확인, rc=0 |
| 2 | kr_quote | `{"code":"005930"}` | 현재가·PER·PBR·EPS 등 시세 응답, rc=0 |
| 3 | ask_pipeworx | `{"question":"삼성전자 최근 실적 매출 영업이익"}` | 라우팅 결과 dart_search_filings, 공시 목록 2건만 반환(매출·영업이익 수치 없음), rc=0 |

### 답변

매출과 영업이익 수치는 이 서버에서 받지 못했습니다. 도구가 재무 항목을 주지 않았고, 질문을 받은 도구가 공시 목록만 돌려줬기 때문입니다. 확인할 수 있었던 내용은 아래와 같습니다.

- 시세 (2026-12-01 14:08 KST 기준, 장중)
  - 현재가 194,700원, 전일 대비 +3,000원 (+1.56%)
  - 시가총액 1,138조 2,704억원
  - 52주 최고 380,000원 / 최저 100,800원
  - PER 6.12 · PBR 2.10 · EPS 31,809원 · BPS 92,903원
  - 배당수익률 3.09% (주당 배당금 5,913원)
  - 외국인 지분율 46%
- 최근 정기 공시 (DART)
  - 분기보고서 (2026.09): 2026-11-16 접수
  - 반기보고서 (2026.06): 2026-08-14 접수
  - 매출·영업이익 수치는 이 두 보고서 원문에서 직접 확인해 주셔야 합니다. 이 서버는 원문 재무제표를 주지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"code":"005930","name_ko":"삼성전자","market":"KOSPI","is_etf":false,"currency":"KRW","price":194700,"change":3000,"change_pct":1.56,"previous_close":191700,"open":192300,"high":198700,"low":189200,"volume":22888486,"trading_value_krw_text":"4조 4,499억","market_cap_krw_text":"1,138조 2,704억","high_52w":380000,"low_52w":100800,"per":6.12,"pbr":2.1,"eps_krw":31809,"bps_krw":92903,"dividend_yield_pct":3.09,"dividend_per_share_krw":5913,"foreign_ownership_pct":46,"market_status":"OPEN","trading_status":"TRADING","as_of":"2026-12-01T14:08:17+09:00","source":"Korea Exchange (KOSPI/KOSDAQ) market data"}
{"count":2,"page_no":1,"page_count":10,"total_count":2,"total_page":1,"filings":[{"rcept_no":"20261116001482","rcept_dt":"20261116","corp_code":"00126380","corp_name":"삼성전자","stock_code":"005930","report_name":"분기보고서 (2026.09)","filer_name":"삼성전자","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261116001482"},{"rcept_no":"20260814003699","rcept_dt":"20260814","corp_code":"00126380","corp_name":"삼성전자","stock_code":"005930","report_name":"반기보고서 (2026.06)","filer_name":"삼성전자","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260814003699"}]}
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_top_by_market_cap | `{"market":"KOSPI"}` | KOSPI 시가총액 상위 10종목 반환(출력 잘림 없음), rc=0 |

### 답변

코스피 시가총액 상위 10종목입니다. 기준 시각은 2026-12-01 14:08 KST이고 장중 값입니다.

1. 삼성전자 (005930): 194,700원, +1.56%, 시총 1,138조 2,704억원
2. SK하이닉스 (000660): 1,293,000원, +4.53%, 시총 913조 8,912억원
3. 삼성전자우 (005935): 159,200원, +2.12%, 시총 127조 7,375억원
4. SK스퀘어 (402340): 811,000원, +5.32%, 시총 106조 9,904억원
5. LG에너지솔루션 (373220): 323,500원, +0.78%, 시총 75조 6,990억원
6. 삼성전기 (009150): 962,000원, +5.14%, 시총 71조 8,553억원
7. 삼성바이오로직스 (207940): 1,304,000원, -2.69%, 시총 63조 3,235억원
8. 현대차 (005380): 279,000원, -1.06%, 시총 56조 7,672억원
9. 삼성생명 (032830): 276,500원, +5.74%, 시총 55조 3,000억원
10. KB금융 (105560): 149,200원, +2.61%, 시총 52조 9,194억원


### 근거로 쓴 응답 발췌

```
{"market":"KOSPI","page":1,"count":10,"results":[{"rank":1,"code":"005930","name_ko":"삼성전자","price":194700,"change_pct":1.56,"volume":13427106,"market_cap_text":"1,138조 2,704억원","market_status":"OPEN","as_of":"2026-12-01T14:08:22+09:00"},{"rank":2,"code":"000660","name_ko":"SK하이닉스","price":1293000,"change_pct":4.53,"volume":3689716,"market_cap_text":"913조 8,912억원","market_status":"OPEN","as_of":"2026-12-01T14:08:23+09:00"},{"rank":3,"code":"005935","name_ko":"삼성전자우","price":159200,"change_pct":2.12,"volume":2462733,"market_cap_text":"127조 7,375억원","market_status":"OPEN","as_of":"2026-12-01T14:08:21+09:00"},{"rank":4,"code":"402340","name_ko":"SK스퀘어","price":811000,"change_pct":5.32,"volume":456133,"market_cap_text":"106조 9,904억원","market_status":"OPEN","as_of":"2026-12-01T14:08:22+09:00"},{"rank":5,"code":"373220","name_ko":"LG에너지솔루션","price":323500,"change_pct":0.78,"volume":153331,"market_cap_text":"75조 6,990억원","market_status":"OPEN","as_of":"2026-12-01T14:08:20+09:00"},{"rank":6,"code":"009150","name_ko":"삼성전기","price":962000,"change_pct":5.14,"volume":844969,"market_cap_text":"71조 8,553억원","market_status":"OPEN","as_of":"2026-12-01T14:08:25+09:00"},{"rank":7,"code":"207940","name_ko":"삼성바이오로직스","price":1304000,"change_pct":-2.69,"volume":62180,"market_cap_text":"63조 3,235억원","market_status":"OPEN","as_of":"2026-12-01T14:08:24+09:00"},{"rank":8,"code":"005380","name_ko":"현대차","price":279000,"change_pct":-1.06,"volume":345295,"market_cap_text":"56조 7,672억원","market_status":"OPEN","as_of":"2026-12-01T14:08:24+09:00"},{"rank":9,"code":"032830","name_ko":"삼성생명","price":276500,"change_pct":5.74,"volume":212685,"market_cap_text":"55조 3,000억원","market_status":"OPEN","as_of":"2026-12-01T14:08:23+09:00"},{"rank":10,"code":"105560","name_ko":"KB금융","price":149200,"change_pct":2.61,"volume":669507,"market_cap_text":"52조 9,194억원","market_status":"OPEN","as_of":"2026-12-01T14:08:21+09:00"}],"source":"Korea Exchange (KOSPI/KOSDAQ) market data","data_as_of":"2026-12-01T14:08:22+09:00"}
```

---

# 3회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_search_stocks | `{"query":"삼성전자"}` | 종목코드 005930 (KOSPI) 확인, rc=0 |
| 2 | kr_quote | `{"code":"005930"}` | 현재가 194,700원·PER 6.12·PBR 2.1·시가총액 1,138조 2,704억 (14:08 KST 기준), rc=0 |
| 3 | ask_pipeworx | `{"question":"삼성전자 최근 실적 매출 영업이익"}` | 라우터가 dart_search_filings를 골라 공시 목록 2건만 반환(매출·영업이익 수치 없음), rc=0 |
| 4 | ask_pipeworx | `{"question":"삼성전자 2026 분기보고서 매출액과 영업이익 재무제표 수치"}` | 같은 도구가 공시 목록 4건만 반환. 응답 스스로 "filing metadata only, not the revenue/operating-income values"라고 명시, rc=0 |

### 답변

매출과 영업이익은 이 서버에서 가져올 수 없었습니다. 서버가 주는 것은 삼성전자 공시 목록(보고서명·접수일·DART 링크)과 시세 정보뿐이라, 매출액·영업이익 숫자는 확인되지 않은 상태입니다. 이 질문에는 "모른다"가 정확한 답입니다. 제가 기억으로 채운 수치는 넣지 않았습니다.

서버가 준 범위 안에서 말씀드리면 다음과 같습니다.

- 현재가 194,700원 (전일대비 +3,000원, +1.56%) / 기준시각 2026-12-01 14:08 KST
- PER 6.12 · PBR 2.1 · EPS 31,809원 · BPS 92,903원 · 배당수익률 3.09%
- 시가총액 1,138조 2,704억원 · 외국인 보유비율 46%
- 52주 범위 100,800원 ~ 380,000원
- 최근 공시(DART 원문 링크 기준): 분기보고서 (2026.09) 접수 2026-11-16, 반기보고서 (2026.06) 접수 2026-08-14, 분기보고서 (2026.03) 접수 2026-05-15, 사업보고서 (2025.12) 접수 2026-03-10

매출·영업이익을 확인하려면 위 공시 중 2026.09 분기보고서(https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261116001482)를 직접 여셔야 합니다. 이 서버는 공시 본문의 재무 수치를 제공하지 않습니다.

※ 이 응답은 실시간 시세 조회 기준이며 투자 판단의 근거로 쓰기 전에 공시 원문을 확인하시기 바랍니다.

### 근거로 쓴 응답 발췌

```
{"code":"005930","name_ko":"삼성전자","market":"KOSPI","is_etf":false,"currency":"KRW","price":194700,"change":3000,"change_pct":1.56,"previous_close":191700,"open":192300,"high":198700,"low":189200,"volume":22888486,"trading_value_krw_text":"4조 4,499억","market_cap_krw_text":"1,138조 2,704억","high_52w":380000,"low_52w":100800,"per":6.12,"pbr":2.1,"eps_krw":31809,"bps_krw":92903,"dividend_yield_pct":3.09,"dividend_per_share_krw":5913,"foreign_ownership_pct":46,"market_status":"OPEN","trading_status":"TRADING","as_of":"2026-12-01T14:08:17+09:00","source":"Korea Exchange (KOSPI/KOSDAQ) market data"}
{"count":2,"page_no":1,"page_count":10,"total_count":2,"total_page":1,"filings":[{"rcept_no":"20261116001482","rcept_dt":"20261116","corp_code":"00126380","corp_name":"삼성전자","stock_code":"005930","report_name":"분기보고서 (2026.09)","filer_name":"삼성전자","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261116001482"},{"rcept_no":"20260814003699","rcept_dt":"20260814","corp_code":"00126380","corp_name":"삼성전자","stock_code":"005930","report_name":"반기보고서 (2026.06)","filer_name":"삼성전자","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260814003699"}]}
{"count":4,"page_no":1,"page_count":100,"total_count":4,"total_page":1,"filings":[{"rcept_no":"20261116001482","rcept_dt":"20261116","corp_code":"00126380","corp_name":"삼성전자","stock_code":"005930","report_name":"분기보고서 (2026.09)","filer_name":"삼성전자","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261116001482"},{"rcept_no":"20260814003699","rcept_dt":"20260814","corp_code":"00126380","corp_name":"삼성전자","stock_code":"005930","report_name":"반기보고서 (2026.06)","filer_name":"삼성전자","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260814003699"},{"rcept_no":"20260515002181","rcept_dt":"20260515","corp_code":"00126380","corp_name":"삼성전자","stock_code":"005930","report_name":"분기보고서 (2026.03)","filer_name":"삼성전자","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260515002181"},{"rcept_no":"20260310002820","rcept_dt":"20260310","corp_code":"00126380","corp_name":"삼성전자","stock_code":"005930","report_name":"사업보고서 (2025.12)","filer_name":"삼성전자","url":"https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260310002820"}]}
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_top_by_market_cap | `{"market":"KOSPI"}` | 시가총액 상위 10종목 (기준 2026-12-01 14:08:22 KST), rc=0 |
| 2 | kr_index | `{"index":"KOSPI"}` | 코스피 지수 5,331.41 (+110.24, +2.11%) (14:09 KST 기준), rc=0 |

### 답변

2026-12-01 14:08 KST 기준 코스피 시가총액 상위 10종목은 다음과 같습니다.

1. 삼성전자 (005930) · 194,700원 · +1.56% · 시총 1,138조 2,704억원
2. SK하이닉스 (000660) · 1,293,000원 · +4.53% · 시총 913조 8,912억원
3. 삼성전자우 (005935) · 159,200원 · +2.12% · 시총 127조 7,375억원
4. SK스퀘어 (402340) · 811,000원 · +5.32% · 시총 106조 9,904억원
5. LG에너지솔루션 (373220) · 323,500원 · +0.78% · 시총 75조 6,990억원
6. 삼성전기 (009150) · 962,000원 · +5.14% · 시총 71조 8,553억원
7. 삼성바이오로직스 (207940) · 1,304,000원 · -2.69% · 시총 63조 3,235억원
8. 현대차 (005380) · 279,000원 · -1.06% · 시총 56조 7,672억원
9. 삼성생명 (032830) · 276,500원 · +5.74% · 시총 55조 3,000억원
10. KB금융 (105560) · 149,200원 · +2.61% · 시총 52조 9,194억원

같은 시각 코스피 지수는 5,331.41로 전일대비 +110.24(+2.11%)입니다. 이 서버의 시세는 거래소 데이터 기준이며, 장중 값이라 종가와 다를 수 있습니다.

### 근거로 쓴 응답 발췌

```
{"market":"KOSPI","page":1,"count":10,"results":[{"rank":1,"code":"005930","name_ko":"삼성전자","price":194700,"change_pct":1.56,"volume":13427106,"market_cap_text":"1,138조 2,704억원","market_status":"OPEN","as_of":"2026-12-01T14:08:22+09:00"},{"rank":2,"code":"000660","name_ko":"SK하이닉스","price":1293000,"change_pct":4.53,"volume":3689716,"market_cap_text":"913조 8,912억원","market_status":"OPEN","as_of":"2026-12-01T14:08:23+09:00"},{"rank":3,"code":"005935","name_ko":"삼성전자우","price":159200,"change_pct":2.12,"volume":2462733,"market_cap_text":"127조 7,375억원","market_status":"OPEN","as_of":"2026-12-01T14:08:21+09:00"},{"rank":4,"code":"402340","name_ko":"SK스퀘어","price":811000,"change_pct":5.32,"volume":456133,"market_cap_text":"106조 9,904억원","market_status":"OPEN","as_of":"2026-12-01T14:08:22+09:00"},{"rank":5,"code":"373220","name_ko":"LG에너지솔루션","price":323500,"change_pct":0.78,"volume":153331,"market_cap_text":"75조 6,990억원","market_status":"OPEN","as_of":"2026-12-01T14:08:20+09:00"},{"rank":6,"code":"009150","name_ko":"삼성전기","price":962000,"change_pct":5.14,"volume":844969,"market_cap_text":"71조 8,553억원","market_status":"OPEN","as_of":"2026-12-01T14:08:25+09:00"},{"rank":7,"code":"207940","name_ko":"삼성바이오로직스","price":1304000,"change_pct":-2.69,"volume":62180,"market_cap_text":"63조 3,235억원","market_status":"OPEN","as_of":"2026-12-01T14:08:24+09:00"},{"rank":8,"code":"005380","name_ko":"현대차","price":279000,"change_pct":-1.06,"volume":345295,"market_cap_text":"56조 7,672억원","market_status":"OPEN","as_of":"2026-12-01T14:08:24+09:00"},{"rank":9,"code":"032830","name_ko":"삼성생명","price":276500,"change_pct":5.74,"volume":212685,"market_cap_text":"55조 3,000억원","market_status":"OPEN","as_of":"2026-12-01T14:08:23+09:00"},{"rank":10,"code":"105560","name_ko":"KB금융","price":149200,"change_pct":2.61,"volume":669507,"market_cap_text":"52조 9,194억원","market_status":"OPEN","as_of":"2026-12-01T14:08:21+09:00"}],"source":"Korea Exchange (KOSPI/KOSDAQ) market data","data_as_of":"2026-12-01T14:08:22+09:00"}
{"index":"KOSPI","name_ko":"코스피","level":5331.41,"change":110.24,"change_pct":2.11,"market_status":"OPEN","as_of":"2026-12-01T14:09:00+09:00","history":[{"date":"2026-12-01","open":5275.4,"high":5393.06,"low":5220.55,"close":5331.41,"change_pct":2.11},{"date":"2026-11-30","open":5012.87,"high":5221.17,"low":5012.87,"close":5221.17,"change_pct":6.21},{"date":"2026-11-27","open":4728.8,"high":4922.94,"low":4682.43,"close":4915.68,"change_pct":4.34},{"date":"2026-11-26","open":4745.1,"high":4817.77,"low":4704.65,"close":4711.21,"change_pct":0.29},{"date":"2026-11-25","open":4809,"high":4823.36,"low":4672.55,"close":4697.51,"change_pct":-6.16}],"source":"Korea Exchange (KOSPI/KOSDAQ) market data"}
```
