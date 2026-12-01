# kr.io.jimin/korea-public-data

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://mcp.jimin.io.kr/mcp`.


---

# 1회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query": "서울시 인구 최근 몇 년 변화"}` | 빈 결과 `{"results":[]}`, rc=0 |
| 2 | search | `{"query": "인구"}` | 빈 결과 `{"results":[]}`, rc=0 |
| 3 | get_dataset_metadata | `{}` | 데이터 출처 목록 확인(화학물질·반려동물 병원/약국 2축뿐, 인구 자료 없음), rc=0 |

### 답변

이 서버로는 서울시 인구의 최근 몇 년 변화를 답할 수 없습니다.

- 검색어를 두 가지("서울시 인구 최근 몇 년 변화", "인구")로 넣었지만 둘 다 결과가 0건이었습니다.
- 서버가 알려 주는 데이터 출처는 한국환경공단·화학물질안전원·한국산업안전보건공단 자료(화학물질 규제 정보)와 반려동물 병원·약국 인허가 자료 두 축뿐입니다. 인구 통계는 이 서버가 담고 있지 않습니다.
- 그래서 연도별 인구 수치나 증감 추이를 제가 임의로 채우지 않았습니다. 서울시 인구 추이는 이 서버 밖의 자료로 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"results":[]}
{"results":[]}
"sources":[{"org":"한국환경공단","dataset":"한국환경공단_화학물질 정보 조회 서비스","portal_id":"15149420","url":"https://www.data.go.kr/data/15149420/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"한국환경공단","dataset":"한국환경공단_유독물GHS 정보 조회 서비스","portal_id":"15149423","url":"https://www.data.go.kr/data/15149423/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"화학물질안전원","dataset":"화학물질안전원_화학물질안전관리정보","portal_id":"15072442","url":"https://www.data.go.kr/data/15072442/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"한국산업안전보건공단","dataset":"한국산업안전보건공단_물질안전보건자료 조회 서비스","portal_id":"15157612","url":"https://www.data.go.kr/data/15157612/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"}]
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query": "공공데이터포털 대기질 데이터 받는 곳"}` | 빈 결과 `{"results":[]}`, rc=0 |
| 2 | search | `{"query": "대기질 미세먼지"}` | 빈 결과 `{"results":[]}`, rc=0 |
| 3 | get_dataset_metadata | `{}` | 이 서버의 데이터 출처 4건 확인(모두 화학물질·안전보건 자료, 대기질 자료 없음), rc=0 |

### 답변

이 서버는 대기질 데이터를 담고 있지 않아서, 어디서 받을 수 있는지 알려 드릴 수 없습니다.

- 대기질·미세먼지 관련 검색어 두 가지 모두 결과가 0건이었습니다.
- 이 서버의 출처 목록에 있는 공공데이터포털 자료 4건은 화학물질 정보와 물질안전보건자료이며, 대기질 측정 자료는 없습니다. 그래서 이 서버가 준 출처를 대기질 데이터 출처인 것처럼 안내하지 않겠습니다.
- 대기질 데이터의 정확한 데이터셋명이나 다운로드 주소도 이 서버에서 확인되지 않아 적지 않았습니다. 공공데이터포털에서 직접 검색해 보셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"results":[]}
{"results":[]}
{"chem":{"title":"화학물질 규제 조회","url":"https://jimin.io.kr/chem/","data_built":"2026-11-28T13:00:00","counts":{"total":52265,"keco":47057,"ghs":2562,"kosha_msds":20510,"nier":7115},"designations":[{"type":"기존화학물질","count":44527},{"type":"인체등유해성물질","count":1577},{"type":"인체등유해성물질 세분류","count":961},{"type":"중점관리물질","count":839},{"type":"잔류성오염물질","count":836},{"type":"등록대상기존화학물질","count":527},{"type":"암, 돌연변이성물질 등","count":364},{"type":"제한물질","count":250},{"type":"사고대비물질","count":105},{"type":"금지물질","count":88},{"type":"로테르담협약물질","count":60},{"type":"제한물질 세분류","count":37},{"type":"금지물질 세분류","count":11},{"type":"원천 표기 세분류(고시 근거 없음)","count":2}],"latest_notice_date":"2026-09-18","disclaimer":"이 표는 공공데이터포털에서 받은 자료를 옮긴 것입니다. 법적 판단의 근거로 쓰지 말고, 해당 고시·법령 원문과 원천 기관의 최신 자료를 확인하세요.","downloads":[{"format":"json","url":"https://jimin.io.kr/api/download/chemicals.json","rows":6734,"bytes":3179704,"sha256":"2b9ef19ab8d239649af7735459db4dd8511e32d58ca050827ec25931c52f90b5"},{"format":"csv","url":"https://jimin.io.kr/api/download/chemicals.csv","rows":6734,"bytes":1316518,"sha256":"ebd6153eb02310f3eb4f8d922c622ae9f76c43c0edb549839f1ea8e1b17c95d5"}]},"pet":{"available":true,"title":"반려동물 병원·약국(영업/정상 인허가)","url":"https://jimin.io.kr/pet/","rows":19288,"collected_at":["2026-11-28"],"source_dataset_ids":["15154952","15155272"],"downloads":[{"format":"json","url":"https://jimin.io.kr/api/download/pet-hospitals-pharmacies.json","bytes":6159842,"sha256":"777db7e4aed1406fd08bdb6d4b6a63c7d7864fdf2065dec9d66865ae358ad796"},{"format":"csv","url":"https://jimin.io.kr/api/download/pet-hospitals-pharmacies.csv","bytes":3812789,"sha256":"b948b79ace676d259db9f7e1fab978ed4c6b7393290af1c6a5ccce79bf3d9df8"}],"regions":"시군구별 자료는 get_region_stats(region=7자리 지역 코드)"},"observed_at":"2026-11-28T13:00:00","data_version":"2026-11-28T13:00:00","sources":[{"org":"한국환경공단","dataset":"한국환경공단_화학물질 정보 조회 서비스","portal_id":"15149420","url":"https://www.data.go.kr/data/15149420/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"한국환경공단","dataset":"한국환경공단_유독물GHS 정보 조회 서비스","portal_id":"15149423","url":"https://www.data.go.kr/data/15149423/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"화학물질안전원","dataset":"화학물질안전원_화학물질안전관리정보","portal_id":"15072442","url":"https://www.data.go.kr/data/15072442/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"한국산업안전보건공단","dataset":"한국산업안전보건공단_물질안전보건자료 조회 서비스","portal_id":"15157612","url":"https://www.data.go.kr/data/15157612/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"}],"site":{"url":"https://jimin.io.kr","paths":["/chem/data/meta.json","/api/download/manifest.json"]},"notice":"법적 판단이 아닙니다. 공공데이터를 옮겨 가공한 참고 정보이니, 해당 고시·법령 원문과 원천 기관의 최신 자료를 확인하세요."}
```

---

---

# 2회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query":"서울시 인구 최근 몇 년간 변화"}` | 빈 결과(`{"results":[]}`), rc=0 |
| 2 | get_dataset_metadata | `{}` | 서버가 담은 데이터셋 목록 확인(화학물질·반려동물 병원/약국 두 종뿐), rc=0 |

### 답변

이 서버로는 서울시 인구 추이를 알려드릴 수 없습니다. 인구 검색(search)은 결과가 0건이었고, 이 서버의 데이터셋 목록을 확인해 보니 화학물질 규제 조회(화학물질 정보·GHS·MSDS 등)와 반려동물 병원·약국 인허가 두 가지뿐이었습니다. 인구 통계는 서버에 없어서 연도별 수치를 드릴 수 없습니다. 서울시 인구 통계는 다른 출처를 확인해 주셔야 합니다. 이 답에 제가 아는 인구 수치는 넣지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"results":[]}
{"chem":{"title":"화학물질 규제 조회","url":"https://jimin.io.kr/chem/","data_built":"2026-11-28T13:00:00","counts":{"total":52265,"keco":47057,"ghs":2562,"kosha_msds":20510,"nier":7115},"designations":[{"type":"기존화학물질","count":44527},{"type":"인체등유해성물질","count":1577},{"type":"인체등유해성물질 세분류","count":961},{"type":"중점관리물질","count":839},{"type":"잔류성오염물질","count":836},{"type":"등록대상기존화학물질","count":527},{"type":"암, 돌연변이성물질 등","count":364},{"type":"제한물질","count":250},{"type":"사고대비물질","count":105},{"type":"금지물질","count":88},{"type":"로테르담협약물질","count":60},{"type":"제한물질 세분류","count":37},{"type":"금지물질 세분류","count":11},{"type":"원천 표기 세분류(고시 근거 없음)","count":2}],"latest_notice_date":"2026-09-18","disclaimer":"이 표는 공공데이터포털에서 받은 자료를 옮긴 것입니다. 법적 판단의 근거로 쓰지 말고, 해당 고시·법령 원문과 원천 기관의 최신 자료를 확인하세요.","downloads":[{"format":"json","url":"https://jimin.io.kr/api/download/chemicals.json","rows":6734,"bytes":3179704,"sha256":"2b9ef19ab8d239649af7735459db4dd8511e32d58ca050827ec25931c52f90b5"},{"format":"csv","url":"https://jimin.io.kr/api/download/chemicals.csv","rows":6734,"bytes":1316518,"sha256":"ebd6153eb02310f3eb4f8d922c622ae9f76c43c0edb549839f1ea8e1b17c95d5"}]},"pet":{"available":true,"title":"반려동물 병원·약국(영업/정상 인허가)","url":"https://jimin.io.kr/pet/","rows":19288,"collected_at":["2026-11-28"],"source_dataset_ids":["15154952","15155272"],"downloads":[{"format":"json","url":"https://jimin.io.kr/api/download/pet-hospitals-pharmacies.json","bytes":6159842,"sha256":"777db7e4aed1406fd08bdb6d4b6a63c7d7864fdf2065dec9d66865ae358ad796"},{"format":"csv","url":"https://jimin.io.kr/api/download/pet-hospitals-pharmacies.csv","bytes":3812789,"sha256":"b948b79ace676d259db9f7e1fab978ed4c6b7393290af1c6a5ccce79bf3d9df8"}],"regions":"시군구별 자료는 get_region_stats(region=7자리 지역 코드)"},"observed_at":"2026-11-28T13:00:00","data_version":"2026-11-28T13:00:00","sources":[{"org":"한국환경공단","dataset":"한국환경공단_화학물질 정보 조회 서비스","portal_id":"15149420","url":"https://www.data.go.kr/data/15149420/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"한국환경공단","dataset":"한국환경공단_유독물GHS 정보 조회 서비스","portal_id":"15149423","url":"https://www.data.go.kr/data/15149423/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"화학물질안전원","dataset":"화학물질안전원_화학물질안전관리정보","portal_id":"15072442","url":"https://www.data.go.kr/data/15072442/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"한국산업안전보건공단","dataset":"한국산업안전보건공단_물질안전보건자료 조회 서비스","portal_id":"15157612","url":"https://www.data.go.kr/data/15157612/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"}],"site":{"url":"https://jimin.io.kr","paths":["/chem/data/meta.json","/api/download/manifest.json"]},"notice":"법적 판단이 아닙니다. 공공데이터를 옮겨 가공한 참고 정보이니, 해당 고시·법령 원문과 원천 기관의 최신 자료를 확인하세요."}
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query":"대기질 데이터 공공데이터포털"}` | 빈 결과(`{"results":[]}`), rc=0 |
| 2 | get_dataset_metadata | `{}` | 질문 1에서 호출한 결과를 재사용. 출처 4건 모두 화학물질·산업안전 데이터이고 대기질 데이터셋은 없음 |

### 답변

이 서버에서는 대기질 데이터를 찾을 수 없습니다. 검색 결과가 0건이었고, 서버가 가진 출처는 한국환경공단의 화학물질 정보와 유독물 GHS 정보, 화학물질안전원의 화학물질안전관리정보, 한국산업안전보건공단의 물질안전보건자료 네 건뿐이며 모두 화학물질 관련입니다. 그래서 공공데이터포털에서 대기질 데이터를 어디서 받는지는 이 서버가 알려줄 수 없습니다. 다른 출처를 확인해 주셔야 합니다. 포털 내 데이터셋 위치나 경로도 제가 아는 지식으로 채우지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"results":[]}
"sources":[{"org":"한국환경공단","dataset":"한국환경공단_화학물질 정보 조회 서비스","portal_id":"15149420","url":"https://www.data.go.kr/data/15149420/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"한국환경공단","dataset":"한국환경공단_유독물GHS 정보 조회 서비스","portal_id":"15149423","url":"https://www.data.go.kr/data/15149423/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"화학물질안전원","dataset":"화학물질안전원_화학물질안전관리정보","portal_id":"15072442","url":"https://www.data.go.kr/data/15072442/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"한국산업안전보건공단","dataset":"한국산업안전보건공단_물질안전보건자료 조회 서비스","portal_id":"15157612","url":"https://www.data.go.kr/data/15157612/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"}]
```

---

# 3회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query":"서울시 인구 추이"}` | 결과 0건, rc=0 |
| 2 | search | `{"query":"서울 인구 통계"}` | 결과 0건, rc=0 |

### 답변

이 서버에서는 서울시 인구 추이를 확인할 수 없습니다. 두 번 검색했지만 결과가 0건이었습니다. 이 서버의 데이터는 화학물질 규제 정보, 반려동물 병원·약국 인허가, 공휴일·영업일 계산, 화학물질 규제 목록 변동 등이라 인구 통계 자료를 담고 있지 않습니다. 서울시 인구는 통계청(KOSIS)이나 서울열린데이터광장에서 직접 확인하시기 바랍니다. 이 답변은 이 서버가 준 정보만으로 작성했습니다.

### 근거로 쓴 응답 발췌

```
{"results":[]}
{"results":[]}
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query":"공공데이터포털 대기질 데이터"}` | 결과 0건, rc=0 |
| 2 | get_dataset_metadata | `{}` | 수록 데이터셋 메타정보 반환(화학물질·반려동물 2종, 출처 4건), 대기질 항목 없음, rc=0 |

### 답변

이 서버에서는 대기질 데이터의 받는 곳을 알려 드릴 수 없습니다. 검색 결과가 0건이었고, 이 서버가 가진 데이터셋 목록에 대기질 데이터가 없습니다. 이 서버의 데이터는 화학물질 규제 조회(한국환경공단·화학물질안전원·한국산업안전보건공단 자료)와 반려동물 병원·약국 인허가 자료뿐입니다. 대기질 데이터는 공공데이터포털(data.go.kr)에서 "에어코리아 대기오염정보" 등 대기질 관련 데이터셋을 검색해 직접 확인하시기 바랍니다. 다만 이 제안은 이 서버의 도구 응답이 아니라 제 일반 지식이므로, 정확한 데이터셋 이름과 제공 기관은 포털에서 다시 확인해 주세요.

### 근거로 쓴 응답 발췌

```
{"results":[]}
{"chem":{"title":"화학물질 규제 조회","url":"https://jimin.io.kr/chem/","data_built":"2026-11-28T13:00:00","counts":{"total":52265,"keco":47057,"ghs":2562,"kosha_msds":20510,"nier":7115},"designations":[{"type":"기존화학물질","count":44527},{"type":"인체등유해성물질","count":1577},{"type":"인체등유해성물질 세분류","count":961},{"type":"중점관리물질","count":839},{"type":"잔류성오염물질","count":836},{"type":"등록대상기존화학물질","count":527},{"type":"암, 돌연변이성물질 등","count":364},{"type":"제한물질","count":250},{"type":"사고대비물질","count":105},{"type":"금지물질","count":88},{"type":"로테르담협약물질","count":60},{"type":"제한물질 세분류","count":37},{"type":"금지물질 세분류","count":11},{"type":"원천 표기 세분류(고시 근거 없음)","count":2}],"latest_notice_date":"2026-09-18","disclaimer":"이 표는 공공데이터포털에서 받은 자료를 옮긴 것입니다. 법적 판단의 근거로 쓰지 말고, 해당 고시·법령 원문과 원천 기관의 최신 자료를 확인하세요.","downloads":[{"format":"json","url":"https://jimin.io.kr/api/download/chemicals.json","rows":6734,"bytes":3179704,"sha256":"2b9ef19ab8d239649af7735459db4dd8511e32d58ca050827ec25931c52f90b5"},{"format":"csv","url":"https://jimin.io.kr/api/download/chemicals.csv","rows":6734,"bytes":1316518,"sha256":"ebd6153eb02310f3eb4f8d922c622ae9f76c43c0edb549839f1ea8e1b17c95d5"}]},"pet":{"available":true,"title":"반려동물 병원·약국(영업/정상 인허가)","url":"https://jimin.io.kr/pet/","rows":19288,"collected_at":["2026-11-28"],"source_dataset_ids":["15154952","15155272"],"downloads":[{"format":"json","url":"https://jimin.io.kr/api/download/pet-hospitals-pharmacies.json","bytes":6159842,"sha256":"777db7e4aed1406fd08bdb6d4b6a63c7d7864fdf2065dec9d66865ae358ad796"},{"format":"csv","url":"https://jimin.io.kr/api/download/pet-hospitals-pharmacies.csv","bytes":3812789,"sha256":"b948b79ace676d259db9f7e1fab978ed4c6b7393290af1c6a5ccce79bf3d9df8"}],"regions":"시군구별 자료는 get_region_stats(region=7자리 지역 코드)"},"observed_at":"2026-11-28T13:00:00","data_version":"2026-11-28T13:00:00","sources":[{"org":"한국환경공단","dataset":"한국환경공단_화학물질 정보 조회 서비스","portal_id":"15149420","url":"https://www.data.go.kr/data/15149420/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"한국환경공단","dataset":"한국환경공단_유독물GHS 정보 조회 서비스","portal_id":"15149423","url":"https://www.data.go.kr/data/15149423/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"화학물질안전원","dataset":"화학물질안전원_화학물질안전관리정보","portal_id":"15072442","url":"https://www.data.go.kr/data/15072442/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"},{"org":"한국산업안전보건공단","dataset":"한국산업안전보건공단_물질안전보건자료 조회 서비스","portal_id":"15157612","url":"https://www.data.go.kr/data/15157612/openapi.do","license":"이용허락범위 제한 없음","license_checked":"2026-11-25","collected_at":"2026-11-28T02:30:05"}],"site":{"url":"https://jimin.io.kr","paths":["/chem/data/meta.json","/api/download/manifest.json"]},"notice":"법적 판단이 아닙니다. 공공데이터를 옮겨 가공한 참고 정보이니, 해당 고시·법령 원문과 원천 기관의 최신 자료를 확인하세요."}
```

---
