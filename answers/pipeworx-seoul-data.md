# io.github.pipeworx-io/seoul-data

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://gateway.pipeworx.io/seoul-data/mcp`.


---

# 1회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"서울시 인구가 최근 몇 년간 어떻게 변했어?"}` | no_match — 라우터가 "서울 인구 시계열을 주는 도구 없음"으로 답함, 도구 미실행, rc=0 |
| 2 | seoul_dataset | `{"service":"서울시 주민등록인구 (구별)"}` | 서버 오류 ERROR-500 (서울 열린데이터광장 upstream_down), rc=1 |

### 답변

이 서버로는 서울시 인구의 연도별 추이를 가져오지 못했습니다. 그래서 몇 년간 인구가 늘었는지 줄었는지 숫자로 말씀드릴 수 없습니다.

- 첫 번째 질문(ask_pipeworx)은 "한국 인구·인구통계를 주는 도구가 없다"는 응답으로 끝났습니다. 인구 조회에 쓸 수 있는 도구(census_population 등)는 미국 지역 전용입니다.
- 서울 열린데이터광장 데이터 중 인구 서비스를 직접 불러 보았지만, 서비스 이름이 맞지 않았거나 원천 서버가 내부 오류(500)를 냈습니다. 어느 쪽인지는 이 서버 응답만으로는 구분되지 않습니다.
- 이 서버에서 확인되는 것은 서울 자치구별 실시간 대기질(seoul_air_quality), 서울 실거래 등입니다. 인구 추이는 이 서버 범위 밖입니다.

이 서버에서는 인구 추이를 확인할 수 없습니다. 이 답은 제가 지어낸 숫자가 없고, 서버가 준 값만 사용했습니다.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","filter_gap":"geo/subject: Seoul (서울시) population time series — no listed tool provides Korean population or demographic data; census_population is restricted to US places","filter_gap_note":"No tool was run. ...","message":"Sorry — we could not match that question to a source. ... Detail: No listed tool covers Korean demographic statistics — census_population and housing_metro_demand are US-only (ACS/Census), and the remaining tools cover Korean corporate filings, market indices, or non-Korean datasets, so Seoul's population trend cannot be retrieved.",...}
{"error":"tool_error","message":"Seoul Open Data (ERROR-500): 서버 오류입니다.\n지속적으로 발생시 열린 데이터 광장으로 문의(Q&A) 바랍니다.","error_class":"upstream_down"}
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?"}` | no_match — 공공데이터포털 카탈로그를 검색하는 도구 없음, 도구 미실행, rc=0 |
| 2 | seoul_air_quality | `{}` | 서울 자치구 대기질 5개 구(샘플 티어) 반환, rc=0 |

### 답변

이 서버로는 공공데이터포털(data.go.kr)에서 대기질 데이터를 어디서 받는지 알려 드릴 수 없습니다. 이 서버에는 공공데이터포털 카탈로그를 검색하는 도구가 없고, 질문도 그 범위로 라우팅되지 않았습니다.

이 서버가 줄 수 있는 대기질 데이터는 서울 자치구별 실시간 측정값입니다. 이번 호출에서는 샘플 티어라 25개 구 중 5개 구만 받았습니다(종로구·중구·용산구·성동구·광진구, 측정시각 2026-12-01 13:00 기준). 전체 구를 보려면 서버 측 이용 자격이 따로 필요하다고 응답에 적혀 있었습니다.

- 종로구: 통합대기지수 100, 보통, 미세먼지(PM10) 61, 초미세먼지(PM2.5) 31
- 중구: 통합대기지수 112, 나쁨, PM10 31, PM2.5 12
- 용산구: 통합대기지수 112, 나쁨, PM10 41, PM2.5 26
- 성동구: 통합대기지수 95, 보통, PM10 36, PM2.5 18
- 광진구: 통합대기지수 90, 보통, PM10 46, PM2.5 19

공공데이터포털의 대기질 데이터셋 위치는 이 서버 응답에서 확인하지 못했습니다. 그래서 어디서 받는지에 대한 안내는 드리지 않습니다.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","filter_gap":"source: 공공데이터포털 (data.go.kr) air-quality datasets — no listed tool searches that portal's catalog; a Korean-portal catalog search tool would be needed. ...","message":"Sorry — we could not match that question to a source. ... Detail: The question asks where to obtain air-quality data from the Korean Public Data Portal (공공데이터포털) — a discovery/how-to question about a data source, not a request for a specific published dataset value. None of the listed tools index or search the Korean Public Data Portal's catalog; ...",...}
{"count":5,"note":"Sample tier returns 5 of 25 districts (the full-key tier needs a Korean-ID Seoul membership).","districts":[{"district":"종로구","measured_at":"202612011300","air_index":"100","grade":"보통","dominant_pollutant":"PM-2.5","pm10":"61","pm25":"31","ozone":"0.036","no2":"0.01","co":"0.3","so2":"0.003"},{"district":"중구","measured_at":"202612011300","air_index":"112","grade":"나쁨","dominant_pollutant":"PM-2.5","pm10":"31","pm25":"12","ozone":"0.038","no2":"0.009","co":"0.3","so2":"0.003"},{"district":"용산구","measured_at":"202612011300","air_index":"112","grade":"나쁨","dominant_pollutant":"PM-2.5","pm10":"41","pm25":"26","ozone":"0.037","no2":"0.01","co":"0.3","so2":"0.002"},{"district":"성동구","measured_at":"202612011300","air_index":"95","grade":"보통","dominant_pollutant":"PM-2.5","pm10":"36","pm25":"18","ozone":"0.036","no2":"0.011","co":"0.3","so2":"0.002"},{"district":"광진구","measured_at":"202612011300","air_index":"90","grade":"보통","dominant_pollutant":"PM-2.5","pm10":"46","pm25":"19","ozone":"0.039","no2":"0.012","co":"0.3","so2":"0.003"}]}
```

---

---

# 2회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question": "서울시 인구가 최근 몇 년간 어떻게 변했어?"}` | no_match — 인구 도구를 찾지 못했다고 응답(본문 error 필드), rc=0 |
| 2 | discover_tools | `{"query": "서울시 주민등록 인구 추이 자치구별 인구 연도별 Seoul population"}` | 후보 8개 중 서울 인구 서비스로 안내된 것은 seoul_dataset뿐, rc=0 |
| 3 | seoul_dataset | `{"service": "SPOP_LOCAL_RESD_DONG", "start": 1, "end": 5}` | 2026-07-31 하루치 동 단위 인구 5행만 수신(샘플 상한), 전체 630,988행 중 5행, rc=0 |

### 답변

이 서버로는 서울시 인구가 몇 년간 어떻게 변했는지 **답할 수 없습니다.** 서울시 전체 인구의 연도별 추이를 주는 도구가 없습니다.

- `ask_pipeworx`는 "서울 인구 통계를 담은 도구가 없다"며 매칭에 실패했습니다. 응답은 census_population과 housing_metro_demand가 미국 지역 전용이라고 설명했습니다.
- 서울 인구와 관련해 찾은 것은 `seoul_dataset`의 `SPOP_LOCAL_RESD_DONG`(동 단위 인구) 하나입니다. 이것을 호출하면 2026-07-31 **하루치** 행이 옵니다. 연도별 비교는 할 수 없습니다.
- 이번에 받은 행은 샘플 5행뿐입니다(전체 630,988행이 있다고 응답에 나옵니다). 종로구 동 몇 곳의 값만 보이므로 서울시 총인구나 증감을 계산할 근거가 아닙니다.
- `seoul-data` 서버의 키가 설정돼 있지 않아(`key_configured: false`) 샘플 티어로만 조회됩니다. 전체 데이터는 키가 필요합니다.

필요한 것: 서울시 연도별 주민등록 인구 통계는 이 서버 밖의 자료입니다. 이 서버 기준으로는 "확인 불가"입니다.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","filter_gap":"geo: Seoul, South Korea — no listed tool covers Korean population statistics; census_population and housing_metro_demand are restricted to US places/metros, so the Seoul trend cannot be retrieved from",
{"name":"seoul_dataset","pack":"seoul-data", ... "description":"Generic passthrough to ANY Seoul Open Data Plaza service by its service name (서비스명), returns the raw rows. Use when a specific Seoul dataset is needed that the named tools don't cover (e.g. "CardSubwayStatsNew" subway ridership, "GetParkingInfo" parking, "tbCycleStationInfo" bike stations, "SPOP_LOCAL_RESD_DONG" population). ...
{"service":"SPOP_LOCAL_RESD_DONG","total_available":630988,"count":5,"rows":[{"STDR_DE_ID":"20260731","TMZON_PD_SE":"00","ADSTRD_CODE_SE":"11110515","TOT_LVPOP_CO":"14304.9203", ...
{"STDR_DE_ID":"20260731","TMZON_PD_SE":"00","ADSTRD_CODE_SE":"11110530","TOT_LVPOP_CO":"10823.5408", ...
{"STDR_DE_ID":"20260731","TMZON_PD_SE":"00","ADSTRD_CODE_SE":"11110540","TOT_LVPOP_CO":"4450.5884", ...
{"STDR_DE_ID":"20260731","TMZON_PD_SE":"00","ADSTRD_CODE_SE":"11110550","TOT_LVPOP_CO":"10581.5303", ...
{"STDR_DE_ID":"20260731","TMZON_PD_SE":"00","ADSTRD_CODE_SE":"11110560","TOT_LVPOP_CO":"20051.2631", ...
"signup_hint":"You've used 44/50 of the free anonymous quota today. ...
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | discover_tools | `{"query": "공공데이터포털 data.go.kr 대기질 미세먼지 PM2.5 에어코리아 데이터 다운로드"}` | 후보 9개 수신. 공공데이터포털이나 data.go.kr 데이터셋 안내는 없음. 서울 실시간 도구와 싱가포르·중국·미국 도구가 나옴, rc=0 |
| 2 | seoul_air_quality | `{}` | 서울 자치구 5곳(샘플 상한, 전체 25곳 중) 실시간 대기질 수신, rc=0 |

### 답변

**공공데이터포털(data.go.kr)에서 대기질 데이터를 어디서 받는지는 이 서버가 알려주지 않습니다.** 포털의 데이터셋 이름, 신청 방법, 다운로드 경로는 도구 응답에 없습니다.

이 서버에서 확인된 대기질 데이터는 다음과 같습니다.

- **서울 자치구 실시간 대기질**(`seoul_air_quality`): PM10, PM2.5, 오존, NO2, CO, SO2, 통합대기환경지수와 등급을 줍니다. 이번 응답은 샘플 티어라 25개 구 중 5곳만 왔습니다. 측정 시각은 2026-12-01 13:00입니다.
  - 종로구 통합지수 100(보통), PM2.5 31
  - 중구 112(나쁨), PM2.5 12
  - 용산구 112(나쁨), PM2.5 26
  - 성동구 95(보통), PM2.5 18
  - 광진구 90(보통), PM2.5 19
- 그 밖의 대기질 도구는 싱가포르(data-gov-sg), 중국(china_air_quality), 미국(AirNow, EPA AQS) 데이터입니다. 한국 전국 데이터는 아닙니다.

포털에서 받는 방법을 알려면 이 서버 밖의 자료를 봐야 합니다. 이 서버 기준으로는 "확인 불가"입니다.

### 근거로 쓴 응답 발췌

```
{"query":"공공데이터포털 data.go.kr 대기질 미세먼지 PM2.5 에어코리아 데이터 다운로드","count":9,"tools":[{"name":"air_quality_pm25","pack":"data-gov-sg", ...
{"name":"observations_in_bbox","pack":"airnow", ... "a month or a year of a city's PM2.5 or ozone history (a January average, a yearly trend) is held in the EPA AQS archive, tool aqs_sample_data."
{"name":"aqs_sample_data","pack":"epa-aqs", ... "Sourced from the EPA Air Quality System. Requires an EPA AQS email + key."
{"name":"seoul_air_quality","pack":"seoul-data", ... "description":"Real-time air quality across Seoul districts (자치구), PM10, PM2.5, ozone, NO2, CO, SO2, the comprehensive air index (CAI), and its grade ...
{"count":5,"note":"Sample tier returns 5 of 25 districts (the full-key tier needs a Korean-ID Seoul membership).","districts":[{"district":"종로구","measured_at":"202612011300","air_index":"100","grade":"보통","dominant_pollutant":"PM-2.5","pm10":"61","pm25":"31", ...
{"district":"중구","measured_at":"202612011300","air_index":"112","grade":"나쁨", ...
{"district":"용산구","measured_at":"202612011300","air_index":"112","grade":"나쁨", ...
```

---

완료 pipeworx-seoul-data r2

---

# 3회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"서울시 인구가 최근 몇 년간 어떻게 변했어?"}` | no_match — 라우터가 "Korean population time series" 도구가 없다고 판정, 도구 실행 없음, rc=0 |
| 2 | seoul_dataset | `{"service":"서울시 주민등록 인구"}` | 서버 오류(ERROR-500, upstream_down), rc=1 |
| 3 | seoul_dataset | `{"service":"SPOP_LOCAL_RESD_DONG","start":1,"end":5}` | 총 630,988행 중 5행만 수신(2026-07-31 단일 시점, 생활인구 행정동별), rc=0 |

### 답변

최근 몇 년간의 서울시 인구 추이는 이 서버에서 답할 수 없습니다. 서울시 인구 시계열을 주는 도구가 없고, 라우터도 같은 판정을 냈습니다.

이 서버에서 확인된 것은 한 시점의 생활인구뿐입니다. `seoul_dataset`으로 `SPOP_LOCAL_RESD_DONG`을 불렀더니 기준일 20260731, 시간대 00의 행정동별 생활인구 행이 왔습니다. 전체 630,988행 중 앞 5행(행정동 코드 11110515·11110530·11110540·11110550·11110560, 응답 필드 기준)만 받았습니다. 이 5행으로는 연도별 변화를 계산할 수 없고, 5행을 합산해 서울 인구라고 말할 수도 없습니다. 응답 필드명(TOT_LVPOP_CO)상 이 값은 주민등록인구가 아니라 생활인구입니다. 5개 행정동 샘플이라 서울 전체 값도 아닙니다.

`seoul_dataset`은 한 번 실패(서버 오류)했고 한 번 성공했습니다. 실패한 호출은 서비스명을 제가 추정해 넣은 것이라 실패 원인이 서버인지 서비스명인지 가리지 못했습니다.

인구 추이는 이 서버 밖의 자료가 필요합니다. 라우터가 지목한 것은 KOSIS(통계청)입니다. 이 서버에서 확인하지 못한 것은 이것뿐입니다.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","filter_gap":"geo/subject: Seoul (서울시) population trend over recent years — no listed tool provides Korean population time series; a Korean statistics source (e.g. KOSIS/Statistics Korea) would be needed",
"filter_gap_note":"No tool was run. ...",
"message":"Sorry — we could not match that question to a source. ...",
"detail":"No listed tool covers Korean demographic statistics: census_population and housing_metro_demand are US-only (Census ACS), ... none returns Seoul population over time."
{"error":"tool_error","message":"Seoul Open Data (ERROR-500): 서버 오류입니다.\n지속적으로 발생시 열린 데이터 광장으로 문의(Q&A) 바랍니다.","feedback_hint":"...","error_class":"upstream_down"}
{"service":"SPOP_LOCAL_RESD_DONG","total_available":630988,"count":5,"rows":[{"STDR_DE_ID":"20260731","TMZON_PD_SE":"00","ADSTRD_CODE_SE":"11110515","TOT_LVPOP_CO":"14304.9203", ...
{"STDR_DE_ID":"20260731","TMZON_PD_SE":"00","ADSTRD_CODE_SE":"11110530","TOT_LVPOP_CO":"10823.5408", ...
{"STDR_DE_ID":"20260731","TMZON_PD_SE":"00","ADSTRD_CODE_SE":"11110540","TOT_LVPOP_CO":"4450.5884", ...
{"STDR_DE_ID":"20260731","TMZON_PD_SE":"00","ADSTRD_CODE_SE":"11110550","TOT_LVPOP_CO":"10581.5303", ...
{"STDR_DE_ID":"20260731","TMZON_PD_SE":"00","ADSTRD_CODE_SE":"11110560","TOT_LVPOP_CO":"20051.2631", ...
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?"}` | no_match — 공공데이터포털(data.go.kr) 카탈로그를 검색하는 도구가 없다고 판정, 도구 실행 없음, rc=0 |
| 2 | discover_tools | `{"query":"공공데이터포털 data.go.kr 대기질 데이터셋 검색 다운로드 서울 대기 측정"}` | 도구 9건 목록 반환. data.go.kr 검색·다운로드 도구는 없음. 서울 대기 관련은 실시간 `seoul_air_quality`뿐, rc=0 |

### 답변

이 서버로는 공공데이터포털에서 대기질 데이터를 어디서 받는지 답할 수 없습니다. 이 서버에는 data.go.kr 데이터셋을 찾거나 내려받는 도구가 없고, 라우터도 같은 판정을 냈습니다.

이 서버에서 대기질을 볼 수 있는 것은 하나입니다. `seoul_air_quality`는 서울 자치구별 실시간 대기질(PM10, PM2.5, 오존, NO2, CO, SO2, 통합대기환경지수와 등급)을 줍니다. 공공데이터포털 데이터셋이 아니라 서울 열린데이터광장 자료이고, 과거 자료는 없습니다. 이 도구는 호출하지 않았습니다. discover_tools 응답에서 "no seoul-data key configured"로 표시돼 키 없이는 동작하지 않을 가능성이 있습니다.

공공데이터포털에서 받는 경로는 이 서버 밖의 것입니다. 저는 그 주소나 데이터셋 이름을 제 지식으로 채우지 않겠습니다. 이 서버는 이 질문의 답을 주지 못합니다.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","filter_gap":"source: 공공데이터포털 (data.go.kr) dataset catalog — no listed tool searches or resolves Korean public-data portal datasets; a data.go.kr catalog/dataset search tool would be needed. ...",
"message":"Sorry — we could not match that question to a source. ...",
"detail":"The question asks where to obtain air-quality data from the Korean Public Data Portal (공공데이터포털, data.go.kr) — a Korean open-data portal. No listed tool covers that portal: the air-quality tools here are US (EPA AQS, AirNow), global (Open-Meteo), or Netherlands (Luchtmeetnet) sources, and none indexes data.go.kr datasets or their download endpoints."
{"query":"공공데이터포털 data.go.kr 대기질 데이터셋 검색 다운로드 서울 대기 측정","count":9,"tools":[{"name":"dart_search_filings","pack":"dart-kr", ...
{"name":"seoul_air_quality","pack":"seoul-data","description":"Real-time air quality across Seoul districts (자치구), PM10, PM2.5, ozone, NO2, CO, SO2, the comprehensive air index (CAI), and its grade (좋음/Good ... 나쁨/Bad). Use for \"air quality in Seoul / <district>\", \"Seoul PM2.5 right now\".", ...
"auth":{"shape":"platform-keyed","detail":"Catalogued as platform-keyed, but Pipeworx has no seoul-data key configured right now — pass your own as `_apiKey` to use it.","byo_key_optional":true,"key_configured":false}
```

---
