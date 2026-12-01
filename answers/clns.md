# io.github.CLNS-KR/clns

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://clns-kr.onrender.com/mcp`.


---

# 1회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 | 
|---|---|---|---|
| 1 | get_service_meta | `{}` | 서비스 메타(코퍼스 버전·범위·티어) 반환, 인구 데이터 항목 없음, rc=0 |
| 2 | assess_import_case | `{"query": "서울시 인구 추이 최근 몇 년간 변화"}` | 판단 불가(UNKNOWN), 규정 신호 없음, 근거 0건, rc=0 |

### 답변

이 서버로는 서울시 인구 변화를 확인할 수 없습니다. 이 서버는 수입 규제·인증·표시 요건을 판정하는 도구이고, 인구 통계 데이터는 가지고 있지 않습니다. 도구 응답에도 인구 관련 항목이 없었고, 질문을 넣은 판정 도구는 "입력에서 해당 규정 신호를 찾지 못했습니다"라고 답했습니다. 인구 추이는 통계청이나 서울시 열린데이터광장 같은 공식 통계에서 직접 확인하시는 것이 맞습니다. 이 답에 제가 아는 인구 수치는 넣지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"tool": "get_service_meta", "ok": true, "result": {"service": "CLNS", "service_subtitle_en": "PRODUCT COMPLIANCE INTELLIGENCE · KOREA", "service_subtitle_ko": "복잡한 한국 수입 규제를 10초 만에 확인", "service_slogan": "Clearance, simplified.", "service_axes": ["CLNS Check", "CLNS Label", "CLNS Intelligence", "CLNS API & MCP"], "stage": "무료 베타 · 결제창 없음", "corpus": {"version": "1.0.8", "verified_on": "2026-11-22", "cases": 25}
{"tool": "assess_import_case", "ok": true, "result": {"assessment_id": "asm_747de15b18d84b47", "schema_version": "0.1.3", "destination": "KR", "jurisdiction": "KR", "origin": null, "origin_source": null, "engine": {"name": "import-compliance", "version": "1.0.8", "corpus_verified_on": "2026-11-22"}, "query": {"text": "서울시 인구 추이 최근 몇 년간 변화", "facts_resolved": {}}, "verdict": {"code": "info_needed", "label_ko": "추가 정보 필요", "label_en": "More information needed", "determinative": false, "note_ko": "판정은 확률적 검토 결과이며, 법적 확정 판단이 아닙니다."}, "answer": {"headline": "입력하신 내용으로는 해당 규정을 특정하지 못했습니다.", "guidance": ["품목명, HS 코드(가능하면 10자리), 수입 목적(판매/자가소비), 제조국을 함께 알려주시면 더 좁혀 볼 수 있습니다.", "입력에서 규정 신호를 찾지 못했습니다. 품목명·HS·목적을 보강해 주세요."]}, "findings": [], "regulation_tags": [], "missing_information": [], "missing_information_detail": [], "evidence": [], "data_provenance": {"policy": "원본 API 1:1 재전송 금지 · 다기관 결합·정규화 결과만 제공", "sources": [{"state": "corpus_only", "note": "실시간 소스 호출 없음(코퍼스·법령 근거만)"}], "checked_at": "2026-12-01T14:06:07+09:00"}
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | assess_import_case | `{"query": "대기질 데이터를 공공데이터포털에서 받는 방법"}` | 판단 불가(UNKNOWN), 규정 신호 없음, 근거 0건, rc=0 |
| 2 | get_legal_basis | `{"law": "대기환경보전법"}` | 법령 존재만 확인(법제처 현행 법령), 조항 요지 0건(match_count 0), rc=0 |

### 답변

이 서버로는 공공데이터포털에서 대기질 데이터를 받는 곳을 안내할 수 없습니다. 서버의 판정 도구는 대기질 데이터 질문을 규정 신호로 인식하지 못했고, 데이터 제공처에 대한 항목도 없습니다. 법령 조회에서는 대기환경보전법이 법제처 현행 법령으로 확인됐지만(시행일 2026-11-12, 출처 법제처 국가법령정보센터), 조항 요지는 나오지 않았고 데이터 다운로드 경로와는 관계가 없습니다. 공공데이터포털(data.go.kr)에서 직접 검색하시는 것이 맞습니다. 이 답에 제가 아는 API 명이나 신청 절차는 넣지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"tool": "assess_import_case", "ok": true, "result": {"assessment_id": "asm_aa37ea9557b54b25", "schema_version": "0.1.3", "destination": "KR", "jurisdiction": "KR", "origin": null, "origin_source": null, "engine": {"name": "import-compliance", "version": "1.0.8", "corpus_verified_on": "2026-11-22"}, "query": {"text": "대기질 데이터를 공공데이터포털에서 받는 방법", "facts_resolved": {}}, "verdict": {"code": "info_needed", "label_ko": "추가 정보 필요", "label_en": "More information needed", "determinative": false, "note_ko": "판정은 확률적 검토 결과이며, 법적 확정 판단이 아닙니다."}, "answer": {"headline": "입력하신 내용으로는 해당 규정을 특정하지 못했습니다.", "guidance": ["품목명, HS 코드(가능하면 10자리), 수입 목적(판매/자가소비), 제조국을 함께 알려주시면 더 좁혀 볼 수 있습니다.", "입력에서 규정 신호를 찾지 못했습니다. 품목명·HS·목적을 보강해 주세요."]}, "findings": [], "regulation_tags": [], "missing_information": [], "missing_information_detail": [], "evidence": [], "data_provenance": {"policy": "원본 API 1:1 재전송 금지 · 다기관 결합·정규화 결과만 제공", "sources": [{"state": "corpus_only", "note": "실시간 소스 호출 없음(코퍼스·법령 근거만)"}], "checked_at": "2026-12-01T14:06:13+09:00"}
{"tool": "get_legal_basis", "ok": true, "result": {"query": {"law": "대기환경보전법", "article": ""}, "match_count": 0, "basis": [], "note_ko": "인용문은 요지 발췌이며, 조문 전체는 원문 URL에서 확인해야 합니다. 출처 표시 없이 재배포할 수 없습니다.", "checked_at": "2026-12-01T14:06:14+09:00", "law_live": {"state": "live", "confirmed": [{"law_name": "대기환경보전법", "law_type": "법률", "ministry": "기후에너지환경부", "promulgated_on": "2025-11-11", "effective_from": "2026-11-12", "status": "현행", "law_id": "001773", "mst": "279785", "url": "https://www.law.go.kr/법령/%EB%8C%80%EA%B8%B0%ED%99%98%EA%B2%BD%EB%B3%B4%EC%A0%84%EB%B2%95", "source": "법제처 국가법령정보센터", "exact_match": true}], "errors": [], "attribution_ko": "출처: 법제처 국가법령정보센터", "note_ko": "시행일자는 법제처 현행 법령 기준입니다. 인용 시 '출처: 법제처 국가법령정보센터'를 빠짐없이 표시해야 하며, 출처를 다른 기관으로 바꾸어 표기할 수 없습니다."}, "schema_version": "0.1.3", "destination": "KR", "jurisdiction": "KR", "origin": null, "origin_source": null}}
```

---

# 2회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_service_meta | `{}` | 서비스 범위 확인: 수입·인증·표시 규제 판정 서버(CLNS), 인구 데이터 도구 없음, rc=0 |
| 2 | assess_import_case | `{"query":"서울시 인구 최근 몇 년간 변화"}` | 판정 "추가 정보 필요"·판단 불가, 규정 신호 없음, 실시간 소스 호출 없음, rc=0 |

### 답변

이 서버로는 서울시 인구 변화를 답할 수 없다. 이 서버는 수입 규제·인증·표시 요건을 판정하는 서버이고, 도구 목록(10종)에 인구·통계 관련 도구가 없다. 실제로 질문을 넣어 보니 "입력에서 규정 신호를 찾지 못했다"며 판단 불가로 돌아왔다. 서울시 인구 추이는 이 서버가 주지 않으므로 다른 출처(예: 통계청·서울열린데이터광장)에서 확인해야 한다. 이 답의 수치는 없다.

### 근거로 쓴 응답 발췌

```
"service_subtitle_ko": "복잡한 한국 수입 규제를 10초 만에 확인"
"service_axes": ["CLNS Check", "CLNS Label", "CLNS Intelligence", "CLNS API & MCP"]
"headline": "입력하신 내용으로는 해당 규정을 특정하지 못했습니다."
"assessment_status": "UNKNOWN", "assessment_status_label_ko": "판단 불가"
"data_provenance": {"policy": "원본 API 1:1 재전송 금지 · 다기관 결합·정규화 결과만 제공", "sources": [{"state": "corpus_only", "note": "실시간 소스 호출 없음(코퍼스·법령 근거만)"}]
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_service_meta | `{}` | 서비스 범위 확인: 수입·인증·표시 규제 판정 서버, 대기질 데이터 도구 없음, rc=0 |
| 2 | assess_import_case | `{"query":"공공데이터포털 대기질 데이터 어디서 받나"}` | 판정 "추가 정보 필요"·판단 불가, 규정 신호 없음, 실시간 소스 호출 없음, rc=0 |

### 답변

이 서버로는 답할 수 없다. 이 서버는 수입·인증·표시 규제 판정 전용이고, 대기질 데이터나 공공데이터포털 데이터셋 목록을 제공하는 도구가 없다. 질의를 넣어 보니 규정 신호를 찾지 못해 판단 불가로 돌아왔다. 대기질 데이터 출처 안내는 이 서버에서 얻은 것이 없으므로 공공데이터포털(data.go.kr)에서 직접 검색해 확인하는 것이 맞다. 이 답에는 데이터 위치나 링크를 적지 않았다.

### 근거로 쓴 응답 발췌

```
"service_axes": ["CLNS Check", "CLNS Label", "CLNS Intelligence", "CLNS API & MCP"]
"headline": "입력하신 내용으로는 해당 규정을 특정하지 못했습니다."
"assessment_status": "UNKNOWN", "assessment_status_label_ko": "판단 불가"
"assessment_status_note_ko": "입력에서 해당 규정 신호를 찾지 못했습니다. 품목명·HS 10자리·수입 목적을 보강해야 합니다."
"data_provenance": {"policy": "원본 API 1:1 재전송 금지 · 다기관 결합·정규화 결과만 제공", "sources": [{"state": "corpus_only", "note": "실시간 소스 호출 없음(코퍼스·법령 근거만)"}]
```

---

---

# 3회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_service_meta | `{}` | 서비스 범위 확인: 수입 규제(통관·인증·표시) 판정 서버, 인구 데이터 없음, rc=0 |
| 2 | assess_import_case | `{"query": "서울시 인구가 최근 몇 년간 어떻게 변했는지"}` | 규정 신호를 찾지 못해 판단 불가(UNKNOWN)로 반환, rc=0 |

### 답변

이 서버로는 서울시 인구 변화를 답할 수 없습니다. 이 서버는 수입 요건·인증·표시·통관 규제를 판정하는 서비스이고, 인구 통계 데이터를 담고 있지 않습니다. 도구 목록에도 인구·통계 관련 도구가 없습니다. 그래서 연도별 인구 수치나 증감 추이를 제시하지 않겠습니다.

인구 통계는 통계청(KOSIS)이나 서울시 통계 포털에서 확인하시는 것이 맞습니다. 이 서버 도구로 확인할 수 있는 것은 수입 품목의 규제 요건 쪽입니다.

### 근거로 쓴 응답 발췌

```
{"tool": "get_service_meta", "ok": true, "result": {"service": "CLNS", "service_subtitle_en": "PRODUCT COMPLIANCE INTELLIGENCE · KOREA", "service_subtitle_ko": "복잡한 한국 수입 규제를 10초 만에 확인", ...
"scope_limits_ko": ["품목분류(HS) 확정, 인증 대행, 통관 대리, 법률 자문을 수행하지 않습니다.", "공공데이터 원본을 그대로 중계하지 않고, 결합·정규화한 판정 결과만 제공합니다.", ...
{"tool": "assess_import_case", "ok": true, "result": {"assessment_id": "asm_64ee5eb9a70949a9", ..., "query": {"text": "서울시 인구가 최근 몇 년간 어떻게 변했는지", "facts_resolved": {}}, "verdict": {"code": "info_needed", "label_ko": "추가 정보 필요", ...}, "answer": {"headline": "입력하신 내용으로는 해당 규정을 특정하지 못했습니다.", "guidance": ["품목명, HS 코드(가능하면 10자리), 수입 목적(판매/자가소비), 제조국을 함께 알려주시면 더 좁혀 볼 수 있습니다.", "입력에서 규정 신호를 찾지 못했습니다. 품목명·HS·목적을 보강해 주세요."]}, "findings": [], ..., "assessment_status": "UNKNOWN", "assessment_status_label_ko": "판단 불가", ...
```
(위 발췌는 줄 중간을 `...`으로 생략했다. 생략 외에는 원문 그대로다.)

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_service_meta | `{}` | 서비스 범위 확인(질문 1과 같은 호출을 재사용), rc=0 |
| 2 | assess_import_case | `{"query": "공공데이터포털에서 대기질 데이터를 어디서 받을 수 있는지"}` | 규정 신호를 찾지 못해 판단 불가(UNKNOWN)로 반환, rc=0 |

### 답변

이 서버로는 대기질 데이터의 출처를 알려드릴 수 없습니다. 이 서버는 수입 규제 판정 서비스이며, 대기질 데이터나 공공데이터포털 데이터셋 목록을 담고 있지 않습니다. 도구 응답도 "입력에서 규정 신호를 찾지 못했다"고만 답했습니다.

공공데이터포털(data.go.kr)에서 "대기오염" 또는 "에어코리아" 등의 키워드로 검색해 보시기를 권합니다. 이 서버는 그 데이터가 어디 있는지 알려주지 못하므로, 여기서 출처나 데이터 위치를 지어내지 않겠습니다.

### 근거로 쓴 응답 발췌

```
{"tool": "get_service_meta", "ok": true, "result": {"service": "CLNS", "service_subtitle_en": "PRODUCT COMPLIANCE INTELLIGENCE · KOREA", "service_subtitle_ko": "복잡한 한국 수입 규제를 10초 만에 확인", ...
"scope_limits_ko": ["품목분류(HS) 확정, 인증 대행, 통관 대리, 법률 자문을 수행하지 않습니다.", "공공데이터 원본을 그대로 중계하지 않고, 결합·정규화한 판정 결과만 제공합니다.", ...
{"tool": "assess_import_case", "ok": true, "result": {"assessment_id": "asm_5c753212e78748e3", ..., "query": {"text": "공공데이터포털에서 대기질 데이터를 어디서 받을 수 있는지", "facts_resolved": {}}, "verdict": {"code": "info_needed", "label_ko": "추가 정보 필요", ...}, "answer": {"headline": "입력하신 내용으로는 해당 규정을 특정하지 못했습니다.", "guidance": ["품목명, HS 코드(가능하면 10자리), 수입 목적(판매/자가소비), 제조국을 함께 알려주시면 더 좁혀 볼 수 있습니다.", "입력에서 규정 신호를 찾지 못했습니다. 품목명·HS·목적을 보강해 주세요."]}, "findings": [], ..., "assessment_status": "UNKNOWN", "assessment_status_label_ko": "판단 불가", ...
```
(위 발췌는 줄 중간을 `...`으로 생략했다. 생략 외에는 원문 그대로다.)

---
