# org.jaryo/korean-companies

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://mcp.jaryo.org`.


---

# 1회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_sources | `{}` | 공공데이터 원천 목록 17건 반환, 인구 통계 원천 없음, rc=0 |

### 답변

이 서버로는 서울시 인구 추이를 답할 수 없습니다.

- 이 서버의 도구는 기업 검증·기업 검색·공공조달·DART 공시 중심입니다. 인구 통계를 주는 도구는 없습니다.
- 서버가 쓰는 공공데이터 원천 목록(list_sources)에도 인구·주민등록 통계 항목이 없습니다. 원천은 기업기본정보, 나라장터, 등기, 주소DB, 공장등록, 식약처 화장품, 국민연금 사업장, 국세청 사업자 상태, DART 등입니다.
- 그래서 몇 년치 서울시 인구 수치나 증감은 제가 드릴 수 없습니다. 제 지식으로 채우지 않았습니다.
- 인구 통계가 필요하면 이 서버 밖의 통계 출처를 직접 확인하셔야 합니다. 이 서버는 기업 정보가 필요할 때 쓰시면 됩니다.

### 근거로 쓴 응답 발췌

```
{"sources":[{"id":"fsc_corp","name_en":"FSC corporate basic information","name_ko":"금융위원회_기업기본정보",
{"id":"g2b_award","name_en":"KONEPS award results","name_ko":"조달청_나라장터 낙찰정보서비스",
{"id":"iros_stats","name_en":"Registry Data Plaza — corporate registry record statistics","name_ko":"대법원 등기정보광장_법인 등기기록 현황",
{"id":"juso_en","name_en":"MOIS English road-name address DB","name_ko":"행정안전부_영문도로명주소DB",
{"id":"kicox_factory","name_en":"KICOX nationwide registered factor
…(이하 생략 — 발췌 500자 상한, 원문은 해당 MCP 호출)
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_sources | `{}` | 공공데이터 원천 목록 17건 반환, 대기질 원천 없음, rc=0 |

### 답변

이 서버는 대기질 데이터의 출처를 알려주지 못합니다.

- 서버의 원천 목록(list_sources)에 대기질·미세먼지·에어코리아 항목이 없습니다.
- 그래서 공공데이터포털에서 어느 데이터셋을 받으면 되는지 이 서버 근거로는 말씀드릴 수 없습니다. 웹 검색은 이 회차에서 쓸 수 없어 찾아보지 않았습니다.
- 확인 방법: 공공데이터포털(data.go.kr)에서 '대기오염', '미세먼지', '에어코리아' 같은 키워드로 직접 검색하시는 것이 가장 확실합니다.

### 근거로 쓴 응답 발췌

```
{"sources":[{"id":"fsc_corp","name_en":"FSC corporate basic information","name_ko":"금융위원회_기업기본정보",
{"id":"g2b_award","name_en":"KONEPS award results","name_ko":"조달청_나라장터 낙찰정보서비스",
{"id":"kicox_factory","name_en":"KICOX nationwide registered factories","name_ko":"한국산업단지공단_전국등록공장현황_등록공장현황자료",
{"id":"mfds_cosmetics_cgmp","name_en":"MFDS cosmetics CGMP-compliant sites","name_ko":"식품의약품안전처_화장품 GMP 적합 업체현황",
{"id":"nps_workplace","name_en":"NPS enrolled workplaces"
…(이하 생략 — 발췌 500자 상한, 원문은 해당 MCP 호출)
```

---

# 2회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_sources | `{}` | 출처 카탈로그 15건 반환(인구 출처 없음), rc=0 |
| 2 | search_companies | `{"q":"서울특별시"}` | HTTP 401 — 서버가 API 키를 요구(우리 호출 실패), rc=3 |

### 답변

이 서버로는 서울시 인구 추이를 답할 수 없습니다.

- 이 서버는 기업·조달·공시·사업장 중심의 데이터 서버입니다. 출처 카탈로그(list_sources)에 있는 15개 출처는 금융위원회 기업기본정보, 조달청 나라장터(낙찰·입찰·계약·사용자), 등기 통계, 도로명주소, 산업단지 공장 현황, 식약처 화장품 관련, 국민연금 사업장, 국세청 사업자 상태, 금감원 Open DART입니다. 인구 통계 출처는 하나도 없습니다.
- 기업 검색(search_companies)은 이번 호출에서 401(API 키 필요)로 실패해, 그 경로로도 확인하지 못했습니다. 다만 이 도구는 기업 검색용이라 인구 질문의 답 경로가 아닙니다.
- 그래서 서울시 인구 수치·증감은 이 서버에서 가져올 수 없고, 제가 임의로 채우지 않겠습니다. 인구 통계는 이 서버 범위 밖입니다.

### 근거로 쓴 응답 발췌

```
{"error": "tools/call 실패: HTTP 401", "body": "{\"jsonrpc\":\"2.0\",\"id\":2,\"error\":{\"code\":-32001,\"message\":\"Send Authorization: Bearer <your Jaryo API key>. Get a free key: https://jaryo.org/keys/\",\"data\":{\"type\":\"https://jaryo.org/problems/invalid-key\",\"title\":\"Missing or invalid API key\",\"status\":401,\"code\":\"unauthorized\",\"detail\":\"Send Authorization: Bearer <your Jaryo API key>. Get a free key: https://jaryo.org/keys/\",\"get_k
…(이하 생략 — 발췌 500자 상한, 원문은 해당 MCP 호출)
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_sources | `{}` | 출처 카탈로그 15건 반환(대기질 출처 없음), rc=0 |
| 2 | search_companies | `{"q":"공공데이터포털 대기질"}` | HTTP 401 — 서버가 API 키를 요구(우리 호출 실패), rc=3 |

### 답변

이 서버로는 대기질 데이터의 출처나 받는 곳을 답할 수 없습니다.

- 출처 카탈로그(list_sources)에 대기질·대기환경 관련 출처가 없습니다. 15개 출처는 모두 기업·조달·공시·도로명주소·산업단지·화장품·국민연금·사업자 상태 데이터입니다.
- 기업 검색(search_companies)은 401(API 키 필요)로 실패해 확인하지 못했습니다. 이 도구도 기업 검색용이라 대기질 경로가 아닙니다.
- 공공데이터포털에서 받는 방법(어떤 데이터셋인지, 주소, 인증키 발급 등)은 이 서버가 주지 않으므로 제가 임의로 적지 않겠습니다. 이 서버 범위 밖이라 공공데이터포털이나 해당 기관 안내에서 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"error": "tools/call 실패: HTTP 401", "body": "{\"jsonrpc\":\"2.0\",\"id\":2,\"error\":{\"code\":-32001,\"message\":\"Send Authorization: Bearer <your Jaryo API key>. Get a free key: https://jaryo.org/keys/\",\"data\":{\"type\":\"https://jaryo.org/problems/invalid-key\",\"title\":\"Missing or invalid API key\",\"status\":401,\"code\":\"unauthorized\",\"detail\":\"Send Authorization: Bearer <your Jaryo API key>. Get a free key: https://jaryo.org/keys/\",\"get_k
…(이하 생략 — 발췌 500자 상한, 원문은 해당 MCP 호출)
```

---

---

# 3회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_sources | `{}` | 출처 카탈로그 반환(16건, 인구 통계 출처 없음), rc=0 |
| 2 | search_companies | `{"q":"서울특별시 인구"}` | HTTP 401 — API 키 필요(우리 호출 실패, 서버의 답이 아님), rc=3 |

### 답변

이 서버로는 서울시 인구 추이를 답할 수 없다. 이 서버는 기업·법인 정보를 다루는 서버이고, 출처 카탈로그(list_sources)에 든 16개 출처는 금융위원회 기업기본정보, 나라장터 낙찰·계약, 대법원 법인등기, 국민연금 가입 사업장, 국세청 사업자 상태, 전자공시(DART), 식품의약품안전처 화장품 등록 정보 등이다. 인구 통계 출처는 없다.

기업 검색(search_companies)으로 "서울특별시 인구"를 찾으려 했지만 API 키가 필요하다는 401 응답을 받아 검색이 실행되지 않았다. 그래서 키가 없는 상태에서 확인할 수 있는 범위는 위 카탈로그뿐이다.

따라서 연도별 서울 인구 수치는 이 서버에서 얻을 수 없고, 수치를 여기서 채우지 않았다. 인구 추이는 이 서버 범위 밖의 질문이다.

### 근거로 쓴 응답 발췌

```
{"sources":[{"id":"fsc_corp","name_en":"FSC corporate basic information","name_ko":"금융위원회_기업기본정보","provider_en":"Financial Services Commission"
{"id":"nps_workplace","name_en":"NPS enrolled workplaces","name_ko":"국민연금공단_국민연금 가입 사업장 내역","provider_en":"National Pension Service"
{"id":"opendart","name_en":"Open DART (FSS electronic disclosure)","name_ko":"금융감독원 전자공시 Open DART","provider_en":"Financial Supervisory Service"
{"error": "tools/call 실패: HTTP 401", "bo
…(이하 생략 — 발췌 500자 상한, 원문은 해당 MCP 호출)
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_sources | `{}` | 출처 카탈로그 반환(16건, 대기질·환경측정 출처 없음), rc=0 |
| 2 | search_companies | `{"q":"대기질 측정"}` | HTTP 401 — API 키 필요(우리 호출 실패, 서버의 답이 아님), rc=3 |

### 답변

이 서버에서는 대기질 데이터의 출처를 확인할 수 없다. 출처 카탈로그에 대기질·환경측정 관련 출처가 없고, 전부 기업·조달·등기·세무·연금·식품의약품 쪽 데이터다. 공공데이터포털(data.go.kr) 항목으로 올라 있는 출처도 이 카탈로그에서는 기업 정보 관련 데이터셋뿐이다.

검색(search_companies)도 API 키가 필요해 401로 막혀 실행되지 않았다. 그래서 이 서버를 통해 공공데이터포털의 대기질 데이터셋을 찾아 안내할 수는 없다. 데이터셋 이름이나 제공 기관을 여기서 지어내지 않았다.

### 근거로 쓴 응답 발췌

```
{"sources":[{"id":"kicox_factory","name_en":"KICOX nationwide registered factories","name_ko":"한국산업단지공단_전국등록공장현황_등록공장현황자료","provider_en":"Korea Industrial Complex Corporation"
{"id":"mfds_cosmetics_cgmp","name_en":"MFDS cosmetics CGMP-compliant sites","name_ko":"식품의약품안전처_화장품 GMP 적합 업체현황"
{"id":"juso_en","name_en":"MOIS English road-name address DB","name_ko":"행정안전부_영문도로명주소DB","provider_en":"Ministry of the Interior and Safety"
{"error": "tools/call 실패: HTTP 4
…(이하 생략 — 발췌 500자 상한, 원문은 해당 MCP 호출)
```

---
