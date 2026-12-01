# io.github.pipeworx-io/kosis-kr

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://gateway.pipeworx.io/kosis-kr/mcp`.


---

# 1회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kosis_search | `{"searchNm": "서울시 인구"}` | 인증 필요 오류(auth_required, "KOSIS requires an API key"), rc=1 |
| 2 | kosis_stat_list | `{}` | 인증 필요 오류(auth_required, "KOSIS requires an API key"), rc=1 |
| 3 | ask_pipeworx | `{"question": "서울시 인구가 최근 몇 년간 어떻게 변했어?"}` | 라우터 no_match(라이브 카탈로그에 매칭 도구 없음), rc=0 |

### 답변

이 서버로는 서울시 인구 추이를 알려 드릴 수 없습니다. 수치를 확인할 수 없어서 연도별 증감도 말씀드릴 수 없습니다.

- 통계청 KOSIS 도구(kosis_search·kosis_stat_list·kosis_stat_data)는 모두 KOSIS API 키가 있어야 동작합니다. 이 서버는 키를 대신 제공하지 않아서 두 번 모두 인증 오류로 돌아왔습니다.
- 자연어 질문(ask_pipeworx)도 인구 통계 도구를 찾지 못했습니다. 라우터 응답에 따르면 서울 인구 시계열을 주는 도구가 없습니다.
- 키는 서버 응답 안내에 따라 KOSIS 오픈API(https://kosis.kr/openapi/)에서 무료로 발급받을 수 있습니다. 발급받은 키를 `_apiKey` 인자로 넘기면 같은 도구로 다시 시도할 수 있습니다. 이 답변에서는 키를 쓰지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"error":"tool_error","message":"KOSIS (Statistics Korea) requires an API key. Contact the operator about platform credentials, or BYO via ?_apiKey=<key> — free registration at https://kosis.kr/openapi/.","signup_hint":"kosis-kr requires an API key. Pass your own inline via the _apiKey argument on this tool, then retry. Or [sign up for a managed account](https://pipeworx.io/signup?via=auth_hint) that remembers your keys across sessions.","credential":{"holder":"caller","state":"absent","detail":"kosis-kr requires an API key and Pipeworx does not front one for it. Pass your own to proceed."},"examples":[{"searchNm":"인구"},{"searchNm":"소비자물가","resultCount":10}],"error_class":"auth_required"}
```
```
{"error":"tool_error","message":"KOSIS (Statistics Korea) requires an API key. Contact the operator about platform credentials, or BYO via ?_apiKey=<key> — free registration at https://kosis.kr/openapi/.","signup_hint":"kosis-kr requires an API key. Pass your own inline via the _apiKey argument on this tool, then retry. Or [sign up for a managed account](https://pipeworx.io/signup?via=auth_hint) that remembers your keys across sessions.","credential":{"holder":"caller","state":"absent","detail":"kosis-kr requires an API key and Pipeworx does not front one for it. Pass your own to proceed."},"examples":[{"parentListId":"A"},{"vwCd":"MT_OTITLE"}],"error_class":"auth_required"}
```
```
{"error":"no_match","filter_gap":"geo/subject: Seoul (서울시) population time series — no listed tool serves Korean demographic data; a Korean statistics source (e.g. KOSIS/행정안전부 주민등록인구) would be needed","filter_gap_note":"No tool was run. The router named a qualifier it could not satisfy: geo/subject: Seoul (서울시) population time series — no listed tool serves Korean demographic data; a Korean statistics source (e.g. KOSIS/행정안전부 주민등록인구) would be needed. If the question can supply that in a form a tool accepts (a code, an identifier, a narrower subject), ask again with it.","message":"Sorry — we could not match that question to a source. Either no tool in our live-data catalog covers it, or the closest candidates (under did_you_mean — call one directly if it fits) were judged not to answer it. That is a gap on our side rather than a statement about whether the information exists. It has been added to our demand log, which is what decides what we build or buy next. Detail: No listed tool covers Korean population statistics: census_population and housing_metro_demand are US-only (ACS), and the remaining tools cover Korean corporate filings, Korean market indices, Swedish/US local datasets, and Fed/earnings data — none can return Seoul's population or its multi-year trend.","logged_to_demand":true,"model":"deepseek/deepseek-v4.1-flash", …(이하 생략: 후보 도구 목록)
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question": "공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?"}` | 라우터 no_match(공공데이터포털 카탈로그 도구 없음, 미매칭 수요로 기록됨), rc=0 |
| 2 | discover_tools | `{"query": "공공데이터포털 data.go.kr 대기질 air quality Korea public data"}` | 도구 8종 반환(공공데이터포털 도구는 없음, 서울 실시간 대기질·미국·중국·네덜란드 소스), rc=0 |

### 답변

이 서버로는 공공데이터포털(data.go.kr)에서 대기질 데이터를 어디서 받는지 안내받을 수 없습니다. 이 서버에는 data.go.kr 데이터셋을 찾거나 검색하는 도구가 없습니다.

- 라우터는 "공공데이터포털 카탈로그를 검색하는 도구 없음"이라고 답했고, 이 질문은 미매칭 수요로 기록됐습니다.
- 도구 탐색 결과에 나온 대기질 도구는 서울시 자치구별 실시간 대기질(seoul_air_quality), 미국 EPA AQS·AirNow·WAQI, 중국 국가환경모니터링센터, 네덜란드 RIVM 데이터입니다. 이 중 어느 것도 data.go.kr 데이터셋 목록이 아닙니다.
- 서울시 실시간 대기질 도구는 유료 게이트 상태이고 서울 데이터 팩에 키가 설정돼 있지 않아서 키를 넘겨야 합니다. 이 답변에서는 호출하지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"error":"no_match","filter_gap":"source: 공공데이터포털 (data.go.kr) air-quality dataset catalog — no listed tool searches Korean public-data portal datasets; the air-quality tools available are US/global/NL sources only","filter_gap_note":"No tool was run. The router named a qualifier it could not satisfy: source: 공공데이터포털 (data.go.kr) air-quality dataset catalog — no listed tool searches Korean public-data portal datasets; the air-quality tools available are US/global/NL sources only. If the question can supply that in a form a tool accepts (a code, an identifier, a narrower subject), ask again with it.","message":"Sorry — we could not match that question to a source. Either no tool in our live-data catalog covers it, or the closest candidates (under did_you_mean — call one directly if it fits) were judged not to answer it. That is a gap on our side rather than a statement about whether the information exists. It has been added to our demand log, which is what decides what we build or buy next. Detail: The question asks where to obtain air-quality data from the Korean Public Data Portal (공공데이터포털, data.go.kr) — a discovery/how-to question about a Korean open-data catalog. None of the listed tools index or search data.go.kr: the air-quality tools here cover US EPA AQS, OpenAQ, Open-Meteo and the Dutch RIVM Luchtmeetnet, and the only Korean source tool (dart_search_filings) is corporate disclosures, not public datasets. No tool can answer this.","logged_to_demand":true,"model":"deepseek/deepseek-v4.1-flash", …(이하 생략: 후보 도구 목록)
```
```
{"query":"공공데이터포털 data.go.kr 대기질 air quality Korea public data","count":8,"tools":[{"name":"seoul_air_quality","pack":"seoul-data","description":"Real-time air quality across Seoul districts (자치구), PM10, PM2.5, ozone, NO2, CO, SO2, the comprehensive air index (CAI), and its grade (좋음/Good ... 나쁨/Bad). Use for \"air quality in Seoul / <district>\", \"Seoul PM2.5 right now\".","inputSchema":{"type":"object","properties":{"_apiKey":{"type":"string", …(이하 생략: 출력 길이 때문에 발췌, 도구 8종 중 앞 항목)
```

---

---

# 2회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kosis_search | `{"searchNm": "서울시 인구"}` | 인증 필요 오류(API 키 없음, 플랫폼 키 미제공), rc=1 |
| 2 | ask_pipeworx | `{"question": "서울시 인구가 최근 몇 년간 어떻게 변했어?"}` | 매칭 실패(no_match), 서울 인구 시계열 도구 없음이라고 공시, 도구 미실행, rc=0 |
| 3 | kosis_stat_list | `{}` | 인증 필요 오류(API 키 없음), rc=1 |

### 답변

서울시 인구의 연도별 추이는 이 서버에서 받지 못했습니다. 이유는 두 가지입니다.

- 통계청(KOSIS) 도구 세 종류(kosis_search, kosis_stat_list, kosis_stat_data)는 모두 KOSIS OpenAPI 키가 있어야 동작합니다. 이 서버는 플랫폼 키를 제공하지 않아, 키 없이는 표를 찾거나 시계열을 받을 수 없습니다.
- 라우터(ask_pipeworx)도 "서울 인구 추이를 주는 도구가 목록에 없다"고 답했습니다. 목록의 인구 관련 도구는 미국 Census 기반이거나 한국의 기업 공시·지수 도구뿐입니다.

그래서 몇 년치 서울 인구 수치나 증감은 제가 임의로 채우지 않겠습니다. KOSIS에서 키를 발급받아 `_apiKey`로 넘기면 kosis_search로 서울 인구 표를 찾을 수 있는 구조이지만, 이번 회차에서는 그 경로를 쓰지 못했습니다.

### 근거로 쓴 응답 발췌

```
{"error":"tool_error","message":"KOSIS (Statistics Korea) requires an API key. Contact the operator about platform credentials, or BYO via ?_apiKey=<key> — free registration at https://kosis.kr/openapi/.","signup_hint":"kosis-kr requires an API key. Pass your own inline via the _apiKey argument on this tool, then retry. Or [sign up for a managed account](https://pipeworx.io/signup?via=auth_hint) that remembers your keys across sessions.","credential":{"holder":"caller","state":"absent","detail":"kosis-kr requires an API key and Pipeworx does not front one for it. Pass your own to proceed."},"examples":[{"searchNm":"인구"},{"searchNm":"소비자물가","resultCount":10}],"error_class":"auth_required"}
```
```
{"error":"no_match","filter_gap":"place+subject: Seoul (서울시) population trend over recent years — no Korean demographic/statistics tool is available; a KOSIS/Statistics Korea population time-series source would be needed","filter_gap_note":"No tool was run. ...","message":"Sorry — we could not match that question to a source. ...","detail":"No listed tool covers Korean population statistics — census_population and housing_metro_demand are US-only (Census ACS), and the Korean tools (dart_search_filings, kr_index, ashares_earnings_forecast) cover corporate filings, market indices and A-share guidance, not Seoul's population; no source here can return a multi-year population series for Seoul.","logged_to_demand":true}
```
```
{"error":"tool_error","message":"KOSIS (Statistics Korea) requires an API key. Contact the operator about platform credentials, or BYO via ?_apiKey=<key> — free registration at https://kosis.kr/openapi/.","credential":{"holder":"caller","state":"absent"},"error_class":"auth_required"}
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | ask_pipeworx | `{"question": "공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?"}` | 웹검색형 질문으로 분류되어 거절(triage=web_search_question), 도구 미실행, rc=0 |
| 2 | discover_tools | `{"query": "Korean air quality data 대기질 미세먼지 공공데이터포털 data.go.kr"}` | 8건 반환. 공공데이터포털 안내 도구는 없고 대기질 실측 도구 목록만 있음(서울 실시간 포함, 게이트·키 필요 표시), rc=0 |

### 답변

이 서버로는 공공데이터포털(data.go.kr)에서 대기질 데이터를 어디서 받는지 알 수 없습니다. 서버는 이 질문을 실시간 데이터가 아니라 웹검색 질문으로 분류해 거절했고, 공공데이터포털 이용 안내를 주는 도구도 목록에 없습니다.

대신 목록에서 확인된 대기질 도구는 다음과 같습니다. 이 가운데 한국 것은 하나뿐입니다.

- seoul_air_quality: 서울 자치구별 실시간 대기질(PM10·PM2.5·오존 등). 다만 이 서버에 서울 데이터용 키가 설정돼 있지 않아 `_apiKey`를 직접 넘겨야 하며, 호출당 과금 대상(게이트)입니다.
- 그 밖의 도구는 미국(EPA AirNow)·중국·싱가포르·전 세계 격자(Open-Meteo) 데이터입니다.

공공데이터포털 자체의 대기질 데이터 위치는 이 서버 밖의 정보이므로 여기서 채우지 않습니다.

### 근거로 쓴 응답 발췌

```
{"name":"seoul_air_quality","pack":"seoul-data","description":"Real-time air quality across Seoul districts (자치구), PM10, PM2.5, ozone, NO2, CO, SO2, the comprehensive air index (CAI), and its grade (좋음/Good ... 나쁨/Bad). Use for \"air quality in Seoul / <district>\", \"Seoul PM2.5 right now\".", ... "gated":true, ... "auth":{"shape":"platform-keyed","detail":"Catalogued as platform-keyed, but Pipeworx has no seoul-data key configured right now — pass your own as `_apiKey` to use it.","byo_key_optional":true,"key_configured":false}
```
```
{"query":"Korean air quality data 대기질 미세먼지 공공데이터포털 data.go.kr","count":8, ...
```
```
{"error":"no_match","triage":"web_search_question","message":"This is a web-search question, not a live-data question. Pipeworx is built to feed workflows and production systems with structured live data ... Web search is a premium offering: paid accounts route questions like this through metered web search automatically — https://pipeworx.io/pricing. For a one-off, a general search engine or assistant is the right tool for this class of question."}
```

---

---

# 3회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kosis_search | `{"searchNm":"서울시 인구"}` | 인증 필요 오류(auth_required, API 키 없음), rc=1 |
| 2 | kosis_stat_list | `{}` | 인증 필요 오류(auth_required, API 키 없음), rc=1 |

### 답변

이 서버로는 서울시 인구 추이를 가져오지 못했습니다. 서울시 인구 통계표를 찾는 검색(kosis_search)과 통계표 목록 조회(kosis_stat_list) 모두 KOSIS(통계청) API 키가 있어야 응답하는데, 이 서버는 키를 대신 넣어 주지 않고 저는 키를 가지고 있지 않습니다. 그래서 몇 년간 인구가 어떻게 변했는지에 대한 수치는 제가 임의로 채우지 않았습니다. 이 서버에서 값을 받으려면 KOSIS 오픈API 키를 발급받아 호출에 넣어야 합니다(발급처는 서버 응답에 적힌 https://kosis.kr/openapi/).

### 근거로 쓴 응답 발췌

```
{"error":"tool_error","message":"KOSIS (Statistics Korea) requires an API key. Contact the operator about platform credentials, or BYO via ?_apiKey=<key> — free registration at https://kosis.kr/openapi/.","signup_hint":"kosis-kr requires an API key. Pass your own inline via the _apiKey argument on this tool, then retry. Or [sign up for a managed account](https://pipeworx.io/signup?via=auth_hint) that remembers your keys across sessions.","credential":{"holder":"caller","state":"absent","detail":"kosis-kr requires an API key and Pipeworx does not front one for it. Pass your own to proceed."},"examples":[{"searchNm":"인구"},{"searchNm":"소비자물가","resultCount":10}],"error_class":"auth_required"}
```

```
{"error":"tool_error","message":"KOSIS (Statistics Korea) requires an API key. Contact the operator about platform credentials, or BYO via ?_apiKey=<key> — free registration at https://kosis.kr/openapi/.","signup_hint":"kosis-kr requires an API key. Pass your own inline via the _apiKey argument on this tool, then retry. Or [sign up for a managed account](https://pipeworx.io/signup?via=auth_hint) that remembers your keys across sessions.","credential":{"holder":"caller","state":"absent","detail":"kosis-kr requires an API key and Pipeworx does not front one for it. Pass your own to proceed."},"examples":[{"parentListId":"A"},{"vwCd":"MT_OTITLE"}],"error_class":"auth_required"}
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | discover_tools | `{"query":"공공데이터포털 대기질 데이터 air quality Korea"}` | 대기질 관련 도구 8건 반환(서울 자치구·중국·미국 AirNow·WAQI·Open-Meteo 등), 공공데이터포털 소스는 없음, rc=0 |
| 2 | ask_pipeworx | `{"question":"공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?"}` | no_match 응답: 공공데이터포털(data.go.kr) 대기질 데이터셋을 색인한 도구가 없다고 하고, 웹검색 질문으로 분류, rc=0 |

### 답변

이 서버에서는 공공데이터포털의 대기질 데이터를 어디서 받는지 알려 주지 못했습니다. 서버 라우터가 공공데이터포털(data.go.kr)을 색인한 도구가 없다고 답했습니다. 서버가 가진 대기질 도구는 서울 자치구 실시간 대기질(seoul_air_quality), 미국 EPA AirNow(observations_in_bbox), WAQI(get_aqi_by_city), Open-Meteo(open_meteo_air_quality), 중국 대기질(china_air_quality)이고, 이 중 서울 도구는 서울 자치구 단위 실시간 값을 주는 도구일 뿐 공공데이터포털 데이터셋의 출처를 알려 주지는 않습니다. 공공데이터포털에서 받을 수 있는 위치·이름·API 여부는 이 서버 응답으로 확인되지 않았으니, 포털에서 직접 확인하셔야 합니다. 이 질문은 서버가 웹검색 질문으로 분류했습니다.

### 근거로 쓴 응답 발췌

```
{"query":"공공데이터포털 대기질 데이터 air quality Korea","count":8,"tools":[{"name":"seoul_air_quality","pack":"seoul-data","description":"Real-time air quality across Seoul districts (자치구), PM10, PM2.5, ozone, NO2, CO, SO2, the comprehensive air index (CAI), and its grade (좋음/Good ... 나쁨/Bad). Use for \"air quality in Seoul / <district>\", \"Seoul PM2.5 right now\".","inputSchema":{"type":"object","properties":{"_apiKey":{"type":"string","description":"Optional API key for this data source. Overrides the platform-provided key, or supplies one for BYO-only sources Pipeworx doesn't front. Free keys are available from the upstream provider."}}},"gated":true,"reachable_via":"ask_pipeworx({question}) on THIS connection (it routes to + runs seoul_air_quality for you — no extra connection needed)"
```

```
{"name":"observations_in_bbox","pack":"airnow","description":"Hourly EPA AirNow monitoring-site observations inside a bounding box for a span of UTC hours (max 24 hours per call): per site and hour, the AQI for ozone, PM2.5, PM10 and NO2 and the measured concentrations for PM2.5, ozone, NO2, CO, SO2 and PM10.
```

```
{"name":"get_aqi_by_city","pack":"waqi","description":"Latest AQI for a city from the World Air Quality Index Project station network.
```

```
{"name":"open_meteo_air_quality","pack":"open-meteo","description":"\"Air quality / AQI in [city]\" / \"is the air safe to breathe in [location]\" / \"pollution levels for [place]\" / \"smoke / smog / wildfire-smoke forecast\" / \"pollen forecast\", global air quality and pollen forecast at any lat/lng.
```

```
{"name":"china_air_quality","pack":"china-air-quality","description":"Real-time air quality (空气质量) for a Chinese city, AQI, pollutant levels and concentrations (PM2.5, PM10, O3, NO2, SO2, CO), quality rating, primary pollutant and station count.
```

```
{"error":"no_match","triage":"web_search_question","filter_gap":"source: 공공데이터포털 (data.go.kr) air-quality datasets — no listed tool indexes the Korean public data portal; the available air-quality tools are US/global/NL sources only","filter_gap_note":"No tool was run. The router named a qualifier it could not satisfy: source: 공공데이터포털 (data.go.kr) air-quality datasets — no listed tool indexes the Korean public data portal; the available air-quality tools are US/global/NL sources only.
```

---
