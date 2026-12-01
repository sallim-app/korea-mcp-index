# datagokr-dev/datagokr

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://datagokr.dev/mcp`. 지금 표기 이름은 `dev.datagokr/datagokr`(같은 주소의 같은 서버).


---

# 1회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query": "서울시 인구 추이"}` | 서울 인구추이 관련 데이터셋 168건(서울특별시 제공, 대부분 외부 링크), rc=0 |
| 2 | show | `{"dataset_id": "15046939"}` | 서울특별시_인구추이(주민등록인구) — 컬럼 정보 없음, 제공기관 링크만 안내, rc=0 |
| 3 | get_preview | `{"dataset_id": "15094732"}` | 첫 행 대신 제공기관 링크만 반환(서울 열린데이터광장), rc=0 |

### 답변

이 서버로는 서울시 인구가 연도별로 어떻게 변했는지 수치를 확인할 수 없습니다. 서버가 준 것은 데이터셋 목록과 제공처 링크뿐이며, 인구 숫자는 한 개도 받지 못했습니다. 그래서 증가·감소 추세나 특정 연도의 인구 수도 말씀드릴 수 없습니다.

서버가 찾아 준 서울 인구 관련 데이터셋은 다음과 같습니다.

- 서울특별시_인구추이 (주민등록인구) 통계 (id 15046939, 갱신 2026-06-21)
- 서울특별시_월별 인구추이(주민등록인구) 통계 (id 15094732, 갱신 2026-06-22)
- 서울특별시_인구추이 (추계인구 증가율 등) 통계 (id 15046953)
- 서울특별시_인구추이 (인구센서스) 통계 (id 15046952)

다만 이 자료들은 파일을 공공데이터포털에서 직접 내려받는 방식이 아니라 서울 열린데이터광장(data.seoul.go.kr)으로 이동해 받아야 합니다. 포털에는 컬럼 정보도 없어서, 받기 전에는 어떤 항목이 들어 있는지도 이 서버로 확인되지 않습니다. 숫자가 필요하면 위 링크에서 원자료를 직접 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"summary":{"total_groups":149,"total_datasets":168,"by_dtype":{"FILE":147,"API":21},"by_access_kind":{"LINK":69,"PORTAL_FILE":76,"OPEN_API":21,"STD_FILE":2},"by_org_level":{"national":53,"local":115},"region_hint":"서울","regions":["서울"],"dtype_hint":null,"note":"지자체별로 나뉜 주제를 접었습니다. group_ids의 id를 show로 펼쳐 보세요.",
"title":"서울특별시_인구추이 (주민등록인구) 통계","org_nm":"서울특별시","dtype":"FILE","access_kind":"LINK","page_url":"https://www.data.go.kr/data/15046939/fileData.do",
"access_note":"외부 링크 — 제공기관 사이트로 이동 / external link to the provider site"
{"id":"15046939","title":"서울특별시_인구추이 (주민등록인구) 통계","org_nm":"서울특별시","category":"공공행정","dtype":"FILE","access_kind":"LINK","page_url":"https://www.data.go.kr/data/15046939/fileData.do","portal_updated":"2026-06-21","access_guide":{"kind":"link","url":"https://data.seoul.go.kr/dataList/DT201004O020001/S/2/datasetView.do","steps":["제공기관 원문 링크에서 해당 자료의 받는 방법을 확인하세요."]},"n_columns":0,"schema_note":"외부 시스템에서 제공하는 자료라 포털에 컬럼 정보가 없습니다. 제공기관 링크를 확인하세요.","columns":[],
{"access_kind":"LINK","ok":true,"access_guide":{"kind":"link","url":"https://data.seoul.go.kr/dataList/DT201004A060002/S/2/datasetView.do","steps":["제공기관 원문 링크에서 해당 자료의 받는 방법을 확인하세요."]},"url":"https://data.seoul.go.kr/dataList/DT201004A060002/S/2/datasetView.do"}
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query": "대기질 측정 데이터"}` | 대기질 관련 데이터셋 279건 중 상위 10건 반환(에어코리아 계열 다수), rc=0 |
| 2 | show | `{"dataset_id": "15122830"}` | 한국환경공단_에어코리아_최종확정 측정자료 — 포털 첨부 파일, 컬럼 정보 없음, rc=0 |
| 3 | download_url | `{"dataset_id": "15122830"}` | 포털 첨부 다운로드 절차 반환(POST→GET 2단계), rc=0 |

### 답변

공공데이터포털에서는 한국환경공단의 에어코리아 측정자료를 찾을 수 있습니다.

- **최종확정 측정자료 (id 15122830, 한국환경공단, 갱신 2026-09-22)**: 포털에서 원문 첨부파일을 로그인이나 인증키 없이 내려받을 수 있습니다. 검색 결과 설명에는 시군구, 망, 측정소코드, 측정소명, 측정일시와 SO2, CO, O3, NO2, PM10, PM25 항목이 적혀 있습니다. 다만 포털에 컬럼 정보는 없어서 실제 파일 구조는 받아서 확인해야 합니다.
- **에어코리아 대기오염정보 오픈API (id 15073861, 한국환경공단)**: 포털에서 활용신청을 한 뒤 본인 serviceKey로 호출하는 방식입니다. 실시간 측정소별 조회용 오픈API(id 15156659)와 통합대기환경지수(CAI) 조회 서비스(id 15140253)도 같은 방식입니다.

파일을 받는 절차는 서버가 이렇게 안내했습니다. 포털 파일 주소에서 원하는 버전의 detail pk를 골라 POST 요청을 보내고, 응답의 atchFileId로 GET 요청을 보내면 파일을 받습니다. 이 서버가 파일을 대신 받아 주지는 않으므로 사용자 컴퓨터에서 직접 진행하셔야 합니다. 목록이 비어 있으면 포털에서 버전을 먼저 확인하라고 했습니다.

API 방식은 활용신청과 본인 키가 필요할 수 있다고 서버가 명시했습니다.

### 근거로 쓴 응답 발췌

```
"title":"한국환경공단_에어코리아_최종확정 측정자료","org_nm":"한국환경공단","dtype":"FILE","access_kind":"PORTAL_FILE","page_url":"https://www.data.go.kr/data/15122830/fileData.do",
"desc_short":"에어코리아_최종확정 측정자료 (시군구, 망, 측정소코드, 측정소명, 측정일시, SO2, CO, O3, NO2, PM10, PM25) 정보 제공하고 있습니다. <br/>해당 자료는 국립환경과학원의 최종확정 자료이며 확
"access_note":"포털 파일 — 원문 첨부는 인증키 없이 다운로드. get_preview는 지원 형식의 첫 행을 확인. odcloud API 조회는 본인 키와 활용신청이 필요할 수 있음 / portal attachment: no key; API access may require approval"
"title":"한국환경공단_에어코리아_대기오염정보_20201125","org_nm":"한국환경공단","dtype":"API","access_kind":"OPEN_API"
"access_note":"오픈API — 본인 계정으로 활용신청 후 serviceKey로 호출 / open API: request access on the portal, then call it with your own serviceKey"
{"id":"15122830","title":"한국환경공단_에어코리아_최종확정 측정자료","org_nm":"한국환경공단","category":"환경기상","dtype":"FILE","access_kind":"PORTAL_FILE","page_url":"https://www.data.go.kr/data/15122830/fileData.do","portal_updated":"2026-09-22","access_guide":{"kind":"portal_file","url":"https://www.data.go.kr/data/15122830/fileData.do","authentication":"원문 첨부 다운로드는 로그인·인증키 불필요","steps":["포털에서 원하는 버전의 원문 첨부파일을 내려받으세요.","odcloud API 경유 조회는 별도 활용신청과 본인 serviceKey가 필요할 수 있습니다."]},"n_columns":0,"schema_note":"포털에 컬럼 정보가 없습니다. 비CSV 자료는 표 형식 파일이 아닐 수 있으니 원문 형식을 확인하세요.","columns":[],
{"access_kind":"PORTAL_FILE","page_url":"https://www.data.go.kr/data/15122830/fileData.do","access_guide":{"kind":"portal_file","url":"https://www.data.go.kr/data/15122830/fileData.do","authentication":"원문 첨부 다운로드는 로그인·인증키 불필요","steps":["포털에서 원하는 버전의 원문 첨부파일을 내려받으세요.","odcloud API 경유 조회는 별도 활용신청과 본인 serviceKey가 필요할 수 있습니다."]},"message":"이 URL을 당신 컴퓨터에서 받으세요.","post_url":"https://www.data.go.kr/tcs/dss/selectFileDataDownload.do","params":{"publicDataPk":"15122830","publicDataDetailPk":"<version_key>","fileDetailSn":1,"publicDataTyCode":"PR0051"},"version_keys":[],"get_url":"https://www.data.go.kr/cmm/cmm/fileDownload.do","get_params":{"atchFileId":"<POST 응답의 atchFileId>","fileDetailSn":1,"insertDataPrcus":"N"},"procedure":"version_keys에서 detail pk를 골라 POST한 뒤 atchFileId로 GET하세요. 목록이 비었으면 포털에서 버전을 확인하세요."}
```

---

---

# 2회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query":"서울시 인구"}` | 서울 관련 데이터셋 목록 반환(연도별 인구 수치 없음), rc=0 |
| 2 | get_preview | `{"dataset_id":"15046939"}` | 첫 행 없음, 제공기관 원문 링크만 반환(외부 링크 자료), rc=0 |
| 3 | show | `{"dataset_id":"15046939"}` | 컬럼 0개, "외부 시스템에서 제공하는 자료라 포털에 컬럼 정보가 없습니다", rc=0 |

### 답변

이 서버로는 서울시 인구가 몇 년간 어떻게 변했는지 **수치로 답할 수 없습니다.** 서버는 인구 관련 데이터셋의 목록과 제공처만 줬고, 연도별 인구 값은 한 건도 주지 않았습니다.

대신 서버가 찾아준 후보 데이터셋은 다음과 같습니다. 실제 수치는 제공기관 원문에서 직접 받으셔야 합니다.

- 서울특별시_인구추이 (주민등록인구) 통계 (데이터셋 15046939, 포털 갱신 2026-06-21): 서울 지역 인구의 변동상황과 연령구조를 다룬다고 적혀 있습니다. 원문은 data.seoul.go.kr에 있습니다.
- 서울특별시_월별 인구추이(주민등록인구) 통계 (15094732, 포털 갱신 2026-06-22): 성별 내국인·외국인 수를 제공한다고 적혀 있습니다.
- 서울특별시_인구추이 (인구센서스) 통계 (15046952, 포털 갱신 2026-06-22): 인구센서스 기반 추이입니다.

수치를 못 드리는 이유: 15046939는 외부 링크 자료라서 서버가 첫 행을 보여주지 못했고, 컬럼 정보도 포털에 없다고 응답했습니다. 그래서 "몇 년간 얼마에서 얼마로"라는 값은 이 서버가 준 근거가 없습니다.

### 근거로 쓴 응답 발췌

```
{"access_kind":"LINK","ok":true,"access_guide":{"kind":"link","url":"https://data.seoul.go.kr/dataList/DT201004O020001/S/2/datasetView.do","steps":["제공기관 원문 링크에서 해당 자료의 받는 방법을 확인하세요."]},"url":"https://data.seoul.go.kr/dataList/DT201004O020001/S/2/datasetView.do"}
{"id":"15046939","title":"서울특별시_인구추이 (주민등록인구) 통계","org_nm":"서울특별시","category":"공공행정","dtype":"FILE","access_kind":"LINK","page_url":"https://www.data.go.kr/data/15046939/fileData.do","portal_updated":"2026-06-21","access_guide":{"kind":"link","url":"https://data.seoul.go.kr/dataList/DT201004O020001/S/2/datasetView.do","steps":["제공기관 원문 링크에서 해당 자료의 받는 방법을 확인하세요."]},"n_columns":0,"schema_note":"외부 시스템에서 제공하는 자료라 포털에 컬럼 정보가 없습니다. 제공기관 링크를 확인하세요.","columns":[],"operations":[],"examples":[],"n_versions":0,"version_keys":[],"operation_names":[]}
{"id":"15046939","title":"서울특별시_인구추이 (주민등록인구) 통계","org_nm":"서울특별시","dtype":"FILE","access_kind":"LINK","page_url":"https://www.data.go.kr/data/15046939/fileData.do","rank":1,"matched_fields":[],"last_probe_ok":null,"group_count":1,"group_ids":["15046939"],"group_orgs":["서울특별시"],"group_kinds":{"LINK":1},"topic_key":"인구추이주민등록인구통계","desc_short":"○ 통계개요<br/>* 통계명 : 인구추이(등록인구)<br/>* 통계종류 : 서울시 인구추이(주민등록인구)를 제공하는 일반ㆍ보고통계<br/>* 작성목적 : 서울지역 인구의 변동상황 및 연령구조를 파악하여 제반 행정사","top_columns":[],"portal_updated":"2026-06-21","org_level":"local","access_note":"외부 링크 — 제공기관 사이트로 이동 / external link to the provider site"}
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query":"대기질 측정"}` | 대기질 관련 데이터셋 270건 중 상위 10건 반환(에어코리아 오픈API, 항만·공항 파일 포함), rc=0 |
| 2 | download_url | `{"dataset_id":"15073861"}` | 에어코리아 대기오염정보는 포털 활용신청 후 본인 serviceKey로 호출하는 오픈API라는 절차 반환, rc=0 |

### 답변

이 서버가 알려준 대기질 데이터 출처는 아래와 같습니다.

1. **에어코리아 대기오염정보 (한국환경공단, 데이터셋 15073861, 오픈API)**: 측정소별 대기오염 정보를 기간별·시도별로 조회하는 서비스라고 적혀 있습니다. 포털에서 해당 데이터셋의 활용신청을 하고, 자동승인인지 심의승인인지와 승인 상태를 확인한 뒤, 승인된 본인 serviceKey로 호출해야 합니다. 포털 주소는 https://www.data.go.kr/data/15073861/openapi.do 입니다. 이 서버는 파일을 대신 저장해 주지 않고 주소와 절차만 알려줬습니다.
2. **해양수산부 항만 일별 대기질 측정 농도 (데이터셋 15166844, 포털 파일)**: 국내 주요 항만의 일별 대기오염 물질 농도 자료입니다. 원문 첨부는 인증키 없이 다운로드한다고 적혀 있습니다.
3. **해양수산부 항만 월별 대기질 측정 농도 격자 (15166836, 포털 파일)**: 항만의 월별 농도를 격자 형태로 정리한 자료입니다. 인증키 없이 받는 파일입니다.
4. **한국공항공사 공항별 실내공기질 측정 정보 (김포공항 등, 포털 파일)**: 공항 터미널 내부의 미세먼지·초미세먼지 등을 담은 자료입니다. 공항별로 데이터셋이 따로 있습니다.

이 서버는 에어코리아 자료의 실제 값이나 컬럼 구조는 조회하지 않았습니다. 그래서 자료가 어떤 항목으로 구성되는지는 이 답에 담지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"id":"15073861","title":"한국환경공단_에어코리아_대기오염정보_20201125","org_nm":"한국환경공단","dtype":"API","access_kind":"OPEN_API","page_url":"https://www.data.go.kr/data/15073861/openapi.do","rank":8,"matched_fields":["측정소명","오염도측정 연-월-일 시간:분","측정자료 상","측정자료 상태정보(점검및교정, 장비점검, 자료이상,","측정자료 상태정보(점검및교정, 장비점검, 자료이상, 통신장애)","측정소 이름","오염도 측정 연-월-일 시간:분","측정망 정보(도시대기, 도로변대기, 국가배경농도, 교외대기, 항만)","오존(O3) 한반도 대기질 예측모델결과 애니메이션 이미지","미세먼지(PM10) 한반도 대기질 예측모델결과 애니메이션 이미지","초미세먼지(PM2.5) 한반도 대기질 예측모델결과 애니메이션 이미지"],"last_probe_ok":null,"group_count":1,"group_ids":["15073861"],"group_orgs":["한국환경공단"],"group_kinds":{"OPEN_API":1},"topic_key":"에어코리아대기오염현황","desc_short":"각 측정소별 대기오염정보를 조회하기 위한 서비스로 기간별, 시도별 대기오염 정보와 통합대기환경지수 나쁨 이상 측정소 내역, 대기질(미세먼지/오존) 예보 통보 내역 등을 조회할 수 있다.api 별 상세기능으로는 측","portal_updated":"2026-06-30","org_level":"national","access_note":"오픈API — 본인 계정으로 활용신청 후 serviceKey로 호출 / open API: request access on the portal, then call it with your own serviceKey"}
{"access_kind":"OPEN_API","page_url":"https://www.data.go.kr/data/15073861/openapi.do","access_guide":{"kind":"portal_api","url":"https://www.data.go.kr/data/15073861/openapi.do","authentication":"데이터셋별 활용신청 및 본인 serviceKey","steps":["공공데이터포털에서 해당 데이터셋의 활용신청을 하세요.","자동승인 또는 심의승인 여부와 승인 상태를 확인하세요.","승인된 serviceKey와 문서의 요청 인자로 호출하세요."]},"message":"이 URL을 당신 컴퓨터에서 받으세요.","url":"https://www.data.go.kr/data/15073861/openapi.do"}
{"id":"15166844","title":"해양수산부_공동활용체계_항만 일별 대기질 측정 농도","org_nm":"해양수산부","dtype":"FILE","access_kind":"PORTAL_FILE","page_url":"https://www.data.go.kr/data/15166844/fileData.do","rank":1,"matched_fields":["측정소","측정월","측정일","측정년도"],"last_probe_ok":null,"group_count":1,"group_ids":["15166844"],"group_orgs":["해양수산부"],"group_kinds":{"PORTAL_FILE":1},"topic_key":"공동활용체계항만일별대기질측정농도","desc_short":"해양수산부가 제공하는 ‘공동활용체계_항만 일별 대기질 측정 농도’ 데이터는 국내 주요 항만을 대상으로 일별로 측정된 대기오염 물질 농도를 집계한 자료입니다. 항만 주변의 대기환경 변화를 파악하고, 해양·수산·어촌 지","top_columns":["지역구분","항구구분","측정소","측정년도","측정월"],"portal_updated":"2026-11-06","org_level":"national","access_note":"포털 파일 — 원문 첨부는 인증키 없이 다운로드. get_preview는 지원 형식의 첫 행을 확인. odcloud API 조회는 본인 키와 활용신청이 필요할 수 있음 / portal attachment: no key; API access may require approval"}
{"id":"15166836","title":"해양수산부_공동활용체계_항만 월별 대기질 측정 농도 격자","org_nm":"해양수산부","dtype":"FILE","access_kind":"PORTAL_FILE","page_url":"https://www.data.go.kr/data/15166836/fileData.do","rank":2,"matched_fields":["측정월","측정년도","측정소명"],"last_probe_ok":null,"group_count":1,"group_ids":["15166836"],"group_orgs":["해양수산부"],"group_kinds":{"PORTAL_FILE":1},"topic_key":"공동활용체계항만월별대기질측정농도격자","desc_short":"해양수산부가 제공하는 ‘공동활용체계_항만 월 대기질 측정 농도 격자’는 국내 주요 항만을 대상으로 월별 대기오염 물질 농도를 격자 형태로 정리한 자료입니다. 항만 주변 대기환경 현황을 파악하고, 항만 운영·환경 관리","top_columns":["지역구분","격자번호","측정소명","측정년도","측정월"],"portal_updated":"2026-11-16","org_level":"national","access_note":"포털 파일 — 원문 첨부는 인증키 없이 다운로드. get_preview는 지원 형식의 첫 행을 확인. odcloud API 조회는 본인 키와 활용신청이 필요할 수 있음 / portal attachment: no key; API access may require approval"}
{"id":"15151857","title":"한국공항공사_김포공항 실내공기질 측정 정보","org_nm":"한국공항공사","dtype":"FILE","access_kind":"PORTAL_FILE","page_url":"https://www.data.go.kr/data/15151857/fileData.do","rank":3,"matched_fields":[],"last_probe_ok":null,"group_count":1,"group_ids":["15151857"],"group_orgs":["한국공항공사"],"group_kinds":{"PORTAL_FILE":1},"topic_key":"김포공항실내공기질측정현황","desc_short":"한국공항공사가 제공하는 “김포공항 실내공기질 측정 정보”는 김포공항 터미널 내부에서 실시간으로 측정된 대기오염 지표를 집계한 데이터셋이다. 해당 데이터는 공항 실내 대기질, 미세먼지(마이크로그램_미터3), 초미세먼지","top_columns":["연도","미세먼지(마이크로그램_미터3)","초미세먼지(마이크로그램_미터3)","이산화탄소(피피엠)","포름알데히드(마이크로그램_미터3)"],"portal_updated":"2026-11-09","org_level":"national","access_note":"포털 파일 — 원문 첨부는 인증키 없이 다운로드. get_preview는 지원 형식의 첫 행을 확인. odcloud API 조회는 본인 키와 활용신청이 필요할 수 있음 / portal attachment: no key; API access may require approval"}
```

---

---

# 3회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query":"서울시 인구"}` | 서울 인구 관련 데이터셋 228개 주제군(261건) 반환, 최상위는 「서울특별시_인구추이 (주민등록인구) 통계」(id 15046939), rc=0 |
| 2 | show | `{"dataset_id":"15046939"}` | 컬럼 정보 없음, 외부 링크(data.seoul.go.kr)로만 안내, rc=0 |

### 답변

이 서버로는 서울시 인구가 몇 년간 어떻게 변했는지 **수치를 확인할 수 없습니다.** 도구가 준 것은 데이터셋 목록과 제공처 링크뿐이고, 연도별 인구 값은 응답에 없습니다.

- 관련 데이터셋은 찾았습니다. 가장 맞는 것은 「서울특별시_인구추이 (주민등록인구) 통계」(서울특별시, 포털 갱신 2026-06-21)입니다. 같은 계열로 「인구추이 (인구센서스) 통계」「인구추이 (추계인구 증가율 등) 통계」「월별 인구추이(주민등록인구) 통계」「주민등록인구 연령별 구별 통계」가 있습니다.
- 다만 이 데이터셋은 외부 링크(서울열린데이터광장)로 이동해 받는 형식이고, 포털에 컬럼 정보가 없습니다. 그래서 이 서버에서 값을 미리 보거나 계산할 수 없습니다.
- 연도별 추이를 보려면 위 링크에서 원자료를 직접 받아 보셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"id":"15046939","title":"서울특별시_인구추이 (주민등록인구) 통계","org_nm":"서울특별시","category":"공공행정","dtype":"FILE","access_kind":"LINK","page_url":"https://www.data.go.kr/data/15046939/fileData.do","portal_updated":"2026-06-21","access_guide":{"kind":"link","url":"https://data.seoul.go.kr/dataList/DT201004O020001/S/2/datasetView.do","steps":["제공기관 원문 링크에서 해당 자료의 받는 방법을 확인하세요."]},"n_columns":0,"schema_note":"외부 시스템에서 제공하는 자료라 포털에 컬럼 정보가 없습니다. 제공기관 링크를 확인하세요.","columns":[],"operations":[],"examples":[],"n_versions":0,"version_keys":[],"operation_names":[]}
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search | `{"query":"대기질 측정 데이터"}` | 대기질 관련 279건 중 상위 10건 반환(에어코리아 최종확정 측정자료 등), rc=0 |
| 2 | download_url | `{"dataset_id":"15122830"}` | 「한국환경공단_에어코리아_최종확정 측정자료」의 받는 방법(포털 원문 첨부, 인증키 불필요) 안내, rc=0 |

### 답변

공공데이터포털(data.go.kr)에서 대기질 데이터는 크게 두 가지 방식으로 받을 수 있습니다.

1. **원문 파일 다운로드 (인증키 불필요)**
   - 「한국환경공단_에어코리아_최종확정 측정자료」(id 15122830, 포털 갱신 2026-09-22): 시군구·측정소별 SO2, CO, O3, NO2, PM10, PM2.5 측정값. 국립환경과학원 최종확정 자료입니다.
   - 받는 곳: https://www.data.go.kr/data/15122830/fileData.do
   - 포털에서 원하는 버전의 원문 첨부파일을 내려받으면 됩니다.
   - 같은 방식의 파일 데이터로 「해양수산부_공동활용체계_항만 일별 대기질 측정 농도」(id 15166844)도 있습니다.
2. **오픈API (본인 활용신청 + 본인 serviceKey 필요)**
   - 「한국환경공단_에어코리아_대기오염정보」(id 15073861), 「에어코리아 측정소별 실시간 측정정보」(id 15156659), 「에어코리아 대기오염통계 현황」(id 15073855), 「통합대기환경지수(CAI) 조회 서비스」(id 15140253) 등이 있습니다.
   - 포털에서 본인 계정으로 활용신청한 뒤 serviceKey로 호출합니다.

참고로 이 서버는 파일의 실제 내용(값)을 주지는 않습니다. 받는 주소와 절차만 안내합니다.

### 근거로 쓴 응답 발췌

```
{"access_kind":"PORTAL_FILE","page_url":"https://www.data.go.kr/data/15122830/fileData.do","access_guide":{"kind":"portal_file","url":"https://www.data.go.kr/data/15122830/fileData.do","authentication":"원문 첨부 다운로드는 로그인·인증키 불필요","steps":["포털에서 원하는 버전의 원문 첨부파일을 내려받으세요.","odcloud API 경유 조회는 별도 활용신청과 본인 serviceKey가 필요할 수 있습니다."]},"message":"이 URL을 당신 컴퓨터에서 받으세요.","post_url":"https://www.data.go.kr/tcs/dss/selectFileDataDownload.do","params":{"publicDataPk":"15122830","publicDataDetailPk":"<version_key>","fileDetailSn":1,"publicDataTyCode":"PR0051"},"version_keys":[],"get_url":"https://www.data.go.kr/cmm/cmm/fileDownload.do","get_params":{"atchFileId":"<POST 응답의 atchFileId>","fileDetailSn":1,"insertDataPrcus":"N"},"procedure":"version_keys에서 detail pk를 골라 POST한 뒤 atchFileId로 GET하세요. 목록이 비었으면 포털에서 버전을 확인하세요."}
```
