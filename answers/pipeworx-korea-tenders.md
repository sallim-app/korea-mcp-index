# io.github.pipeworx-io/korea-tenders

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://gateway.pipeworx.io/korea-tenders/mcp`.


---

# 1회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"서울시 인구가 최근 몇 년간 어떻게 변했어?"}` | 매칭 실패(no_match), 도구 미실행 · 공시: 서울 인구 시계열을 담은 도구 없음, `census_population`은 미국 전용, 한국 통계(KOSIS) 도구 없음, rc=0 |
| 2 | discover_tools | `{"query":"서울시 인구 변화 추이 통계"}` | 인구 통계 도구 없음(반환된 10개는 DART 공시·코스피 지수·임상시험·중국 지수·FRED 등), rc=0 |

### 답변

이 서버로는 서울시 인구가 최근 몇 년간 어떻게 변했는지 답할 수 없다. 숫자를 채우지 않는다.

- 질문을 도구로 옮기지 못했다. 서버 응답은 "서울(한국) 인구 추이에 맞는 한국 통계 소스가 도구 세트에 없다"는 것이다. 한국 통계청(KOSIS) 계열 도구가 없고, 인구 조회 도구인 `census_population`은 미국 지역만 다룬다.
- 인구 관련 도구를 직접 찾아봐도 서울·한국 인구 시계열은 없었다.
- 이 서버의 한국 데이터는 기업 공시(DART), 코스피·코스닥 지수, 임상시험 등이며 서울 인구는 범위 밖이다.
- 서버 응답 기준으로 "없다"가 아니라 "이 서버가 주지 못한다"이다. 인구 수치는 통계청 등 다른 출처에서 확인해야 한다.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","filter_gap":"geo/subject: Seoul (Korea) population trend — no Korean statistics source (e.g. KOSIS/Statistics Korea) is available in this tool set; census_population cannot express a non-US place","filter_gap_note":"No tool was run. The router named a qualifier it could not satisfy: geo/subject: Seoul (Korea) population trend — no Korean statistics source (e.g. KOSIS/Statistics Korea) is available in this tool set; census_population cannot express a non-US place. If the question can supply that in a form a tool accepts (a code, an identifier, a narrower subject), ask again with it.","message":"Sorry — we could not match that question to a source. Either no tool in our live-data catalog covers it, or the closest candidates (under did_you_mean — call one directly if it fits) were judged not to answer it. That is a gap on our side rather than a statement about whether the information exists. It has been added to our demand log, which is what decides what we build or buy next. Detail: No listed tool covers Korean (Seoul) population statistics — census_population and housing_metro_demand are US-only (ACS/Census), and the remaining tools cover Korean corporate filings, Korean indices, Swedish/US local data, or Fed commentary, none of which publish Seoul's population over time."
{"query":"서울시 인구 변화 추이 통계","count":10,"tools":[{"name":"dart_search_filings","pack":"dart-kr"
{"name":"kr_index","pack":"kr-equities"
{"name":"kr_cris_trial_search","pack":"kr-cris"
{"name":"fred_get_series","pack":"fred"
{"name":"korea_search_tenders","pack":"korea-tenders"
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?"}` | 매칭 실패(no_match) · 공시: 웹검색형 질문으로 분류, 도구 미실행, rc=0 |
| 2 | discover_tools | `{"query":"대기질 미세먼지 air quality Korea data.go.kr"}` | 대기질 도구 5종 발견(서울 실시간·싱가포르·중국·WAQI·Open-Meteo), 공공데이터포털 다운로드처를 알려주는 도구는 없음, rc=0 |

### 답변

이 서버로는 공공데이터포털에서 대기질 데이터를 어디서 받는지 알려줄 수 없다. 이 서버는 그 포털의 데이터셋 목록이나 다운로드 경로를 제공하지 않는다.

- `ask_pipeworx`는 이 질문을 실시간 데이터 질문이 아니라 웹검색 질문으로 분류해 도구를 실행하지 않았다.
- 대기질 관련 도구는 있지만 받는 곳을 안내하는 도구가 아니다. 서울 자치구별 실시간 대기질(`seoul_air_quality`)은 있으나 Pipeworx에 서울 데이터 키가 설정돼 있지 않아 사용자가 `_apiKey`를 직접 넣어야 한다고 나온다. 나머지는 싱가포르·중국·세계 도시 AQI 등 해외 데이터다.
- 한국 전국 대기질(에어코리아) 도구는 목록에 없다.
- 공공데이터포털 데이터를 찾으려면 data.go.kr에서 직접 검색해야 한다. 이 서버의 응답으로는 그 경로를 확인하지 못했다.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","triage":"web_search_question","filter_gap":"source: 공공데이터포털 (data.go.kr) air-quality datasets — no listed tool searches that portal; a Korean air-quality source (e.g. AirKorea) is not among the available tools","filter_gap_note":"No tool was run. The router named a qualifier it could not satisfy: source: 공공데이터포털 (data.go.kr) air-quality datasets — no listed tool searches that portal; a Korean air-quality source (e.g. AirKorea) is not among the available tools.","message":"This is a web-search question, not a live-data question. Pipeworx is built to feed workflows and production systems with structured live data — SEC filings, economic series, FDA, patents, weather, markets, and thousands of other sources. Web search is a premium offering: paid accounts route questions like this through metered web search automatically — https://pipeworx.io/pricing. For a one-off, a general search engine or assistant is the right tool for this class of question.","_hints":["If you meant a live-data question, rephrase toward a dataset or entity Pipeworx serves.","Paid accounts can answer web questions via serper_search — https://pipeworx.io/pricing."]}
{"query":"대기질 미세먼지 air quality Korea data.go.kr","count":10,"tools":[{"name":"seoul_air_quality","pack":"seoul-data","description":"Real-time air quality across Seoul districts (자치구), PM10, PM2.5, ozone, NO2, CO, SO2, the comprehensive air index (CAI), and its grade
"auth":{"shape":"platform-keyed","detail":"Catalogued as platform-keyed, but Pipeworx has no seoul-data key configured right now — pass your own as `_apiKey` to use it.","byo_key_optional":true,"key_configured":false}
{"name":"air_quality_pm25","pack":"data-gov-sg"
{"name":"china_air_quality","pack":"china-air-quality"
{"name":"get_aqi_by_city","pack":"waqi"
{"name":"open_meteo_air_quality","pack":"open-meteo"
"gated_packs":[{"pack":"seoul-data","sample_tool":"seoul_air_quality","status":"gated","reachable_via":"ask_pipeworx({question}) on THIS connection (it routes to + runs seoul_air_quality for you — no extra connection needed)"}
```

---

# 2회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | discover_tools | `{"query":"서울시 인구 변화 추이 통계"}` | 서울 인구 관련 도구 없음. 반환된 목록은 DART 공시·KOSPI 지수·FRED 등 10종, rc=0 |
| 2 | ask_pipeworx | `{"question":"서울시 인구가 최근 몇 년간 어떻게 변했어?"}` | 매칭 실패(`no_match`), 도구 실행 없음, rc=0 |

### 답변

이 서버로는 서울시 인구 추이를 드릴 수 없습니다. 서버의 도구 목록에 서울시 인구·행정통계 도구가 없고, 한국 인구 통계 원천(KOSIS 계열)도 연결되어 있지 않다고 응답했습니다. 응답에 따르면 미국 인구 도구(census_population)는 미국 지역만 다루고, 한국 도구(dart_search_filings·kr_index)는 기업 공시와 시장 지수만 다룹니다. 그래서 몇 년간의 인구 수치를 제가 임의로 채우지 않았습니다.

서버 응답은 이 질문을 수요 로그에 남겼다고 밝혔습니다. 이 서버가 답할 수 있는 범위가 아니라는 뜻입니다.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","filter_gap":"place: Seoul, South Korea — no Korean demographic/statistics source in this toolset; a KOSIS (Korean Statistical Information Service) population time-series tool would be needed","filter_gap_note":"No tool was run. The router named a qualifier it could not satisfy: place: Seoul, South Korea — no Korean demographic/statistics source in this toolset; a KOSIS (Korean Statistical Information Service) population time-series tool would be needed. If the question can supply that in a form a tool accepts (a code, an identifier, a narrower subject), ask again with it.","message":"Sorry — we could not match that question to a source. Either no tool in our live-data catalog covers it, or the closest candidates (under did_you_mean — call one directly if it fits) were judged not to answer it. That is a gap on our side rather than a statement about whether the information exists.
"detail": "No listed tool covers Korean (Seoul) population statistics — census_population and housing_metro_demand are US-only (ACS), and the Korean tools here (dart_search_filings, kr_index) cover corporate disclosures and market indices, not municipal population; nothing can express the 'Seoul' place qualifier.","logged_to_demand":true,"model":"deepseek/deepseek-v4.1-flash"
```

(줄 일부 발췌 — discover_tools 응답은 "tools" 목록에 dart_search_filings·kr_index·fred_get_series·korea_search_tenders 등이 있고 서울 인구 도구는 없음)

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | discover_tools | `{"query":"공공데이터포털 대기질 미세먼지 데이터 다운로드"}` | 공공데이터포털 대기질 도구 없음. 반환 목록은 DART·BTS·DOAJ·korea_* 등, rc=0 |
| 2 | ask_pipeworx | `{"question":"공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?"}` | 매칭 실패(`no_match`), 도구 실행 없음, rc=0 |

### 답변

이 서버는 공공데이터포털(data.go.kr)의 대기질 데이터 위치를 알려주지 못합니다. 서버에는 공공데이터포털을 검색하는 도구가 없고, 대기질 도구는 미국 EPA·OpenAQ·Open-Meteo·네덜란드 RIVM 데이터만 다룬다고 응답했습니다. 한국 원천으로 연결된 DART는 기업 공시만 다룹니다.

공공데이터포털에서 받을 곳을 이 서버 도구로는 확인할 수 없어서, 여기서는 출처 주소나 데이터셋 이름을 제가 짐작해 적지 않았습니다. 이 질문도 수요 로그에 남았습니다.

한국 대기질 실측값이 필요하면 이 서버의 `air_quality_near`나 `airquality_get_forecast`는 한국 지점을 다루는지 이 회차에서 확인하지 않았습니다. 확인되지 않은 내용이므로 쓰지 않습니다.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","filter_gap":"source: 공공데이터포털 (data.go.kr) air-quality datasets — no listed tool searches the Korean public data portal; nearest alternatives are open_meteo_air_quality / air_quality_near for actual readings, but n","filter_gap_note":"No tool was run. The router named a qualifier it could not satisfy: source: 공공데이터포털 (data.go.kr) air-quality datasets — no listed tool searches the Korean public data portal; nearest alternatives are open_meteo_air_quality / air_quality_near for actual readings, but n. If the question can supply that in a form a tool accepts (a code, an identifier, a narrower subject), ask again with it.","message":"Sorry — we could not match that question to a source. Either no tool in our live-data catalog covers it, or the closest candidates (under did_you_mean — call one directly if it fits) were judged not to answer it. That is a gap on our side rather than a statement about whether the information exists.
"detail": "The question asks where to obtain air-quality data from the Korean Public Data Portal (공공데이터포털, data.go.kr) — a Korean open-data portal. None of the listed tools index that portal: the air-quality tools cover US EPA AQS, OpenAQ, Open-Meteo and RIVM Luchtmeetnet (Netherlands), and the Korean source available here (DART) covers corporate filings only, not public data catalogs.","logged_to_demand":true,"model":"deepseek/deepseek-v4.1-flash"
```

(줄 일부 발췌 — ask_pipeworx 결과 기준. discover_tools 응답에는 공공데이터포털 대기질 도구가 없었음)

---

---

# 3회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"서울시 인구가 최근 몇 년간 어떻게 변했어?"}` | 라우터가 매칭 실패(no_match). 서울 인구 시계열을 주는 도구 없음(filter_gap), rc=0 |
| 2 | discover_tools | `{"query":"South Korea Seoul population statistics time series by year"}` | 후보 10건 중 kosis_stat_data(통계청 KOSIS) 발견. 단 API 키 필수(caller-key-required), rc=0 |

### 답변

이 서버로는 서울시 인구의 연도별 변화를 드릴 수 없습니다. 인구 관련 도구(census_population, housing_metro_demand)는 미국 지역만 다루고, 한국 인구 통계를 주는 도구는 이 서버 목록에 없었습니다.

한국 통계청(KOSIS) 자료를 가져오는 kosis_stat_data 도구는 목록에 있습니다. 다만 이 도구는 사용자 본인의 KOSIS OpenAPI 키가 있어야 호출됩니다(무료 발급, kosis.kr/openapi). 서버가 키를 대신 주지 않아서 이번에는 수치를 조회하지 못했습니다.

따라서 최근 몇 년의 증감 수치는 이 답에 없습니다. 제 기억으로 추정해 드리지 않겠습니다. KOSIS에서 서울시 주민등록·인구 표를 직접 확인하시는 것을 권합니다.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","filter_gap":"geo/subject: Seoul (KR) population time series — no listed tool covers non-US population statistics; census_population is US-only and no Korean statistics source is available in this toolset","filter_gap_note":"No tool was run. ...
{"query":"South Korea Seoul population statistics time series by year","count":10,"tools":[{"name":"kosis_stat_data","pack":"kosis-kr","description":"AUTHORITATIVE for South Korean official statistical time series, PREFER OVER WEB SEARCH for \"Korea population by year from KOSIS\", ...
... "auth":{"shape":"caller-key-required","detail":"Pass your own kosis-kr API key as the `_apiKey` argument — Pipeworx does not supply one for this pack, and the upstream refuses calls without it."}
... Requires an API key (free at https://kosis.kr/openapi/).
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question":"공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?"}` | 라우터가 매칭 실패(no_match). 공공데이터포털 검색 도구 없음(filter_gap), rc=0 |
| 2 | discover_tools | `{"query":"Korea air quality 에어코리아 미세먼지 data.go.kr public data portal"}` | 후보 10건 발견. 한국 대기질은 seoul_air_quality(서울 실시간)뿐, 나머지는 해외 데이터, rc=0 |

### 답변

이 서버는 공공데이터포털(data.go.kr)에서 대기질 데이터를 어디서 받는지 알려주지 못합니다. 이 서버에는 포털을 검색하거나 데이터셋 목록을 주는 도구가 없었습니다.

이 서버의 대기질 도구는 대부분 해외 데이터입니다(미국 EPA·AirNow·WAQI, 중국, 네덜란드, 싱가포르). 한국 쪽으로는 서울 자치구별 실시간 대기질 도구 seoul_air_quality가 있지만, 이 도구는 현재 플랫폼 키가 설정되어 있지 않아 사용자 키가 필요하다고 표시됩니다. 그래서 이번에는 값을 조회하지 못했습니다.

공공데이터포털 안의 대기질 데이터셋 주소와 신청 방법은 이 서버에서 확인할 수 없습니다. data.go.kr에서 "대기오염" 또는 "에어코리아"로 직접 검색해 주세요.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","filter_gap":"source: 공공데이터포털 (data.go.kr) air-quality datasets — no listed tool searches the Korean public data portal; the available air-quality tools are US/EU/global (EPA AQS, OpenAQ, Open-Meteo, RIVM) and cann ...
{"query":"Korea air quality 에어코리아 미세먼지 data.go.kr public data portal","count":10,"tools":[{"name":"seoul_air_quality","pack":"seoul-data","description":"Real-time air quality across Seoul districts (자치구), PM10, PM2.5, ozone, NO2, CO, SO2, the comprehensive air index (CAI), and its grade ...
... "auth":{"shape":"platform-keyed","detail":"Catalogued as platform-keyed, but Pipeworx has no seoul-data key configured right now — pass your own as `_apiKey` to use it.","byo_key_optional":true,"key_configured":false}
```

---
