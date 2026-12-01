# io.github.pipeworx-io/kr-law

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 호출 주소 `https://gateway.pipeworx.io/kr-law/mcp`.
> **2·3회차를 묻지 않았다** — 법령 도구가 사용자 본인의 법제처 OC 키를 요구했다(auth_required) — 1회차에서 멈췄다. 판정은 grades/의 해당 서버 항목에 있다.


---

# 1회차

## 질문 1: 국가계약법상 수의계약을 할 수 있는 경우가 뭐야? 근거 조문도 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 | 
|---|---|---|---|
| 1 | kr_law_search | `{"query":"국가를 당사자로 하는 계약에 관한 법률"}` | 인증 요구 오류(auth_required), 법령 목록 없음. 재호출에서 rc=1 확인 | 
| 2 | kr_law_search | `{"query":"국가를 당사자로 하는 계약에 관한 법률"}` | 같은 인증 요구 오류, rc=1 |
| 3 | ask_pipeworx | `{"question":"국가계약법상 수의계약을 할 수 있는 경우와 근거 조문"}` | no_match(매칭 도구 없음), 응답은 받음, rc=0 |

### 답변

이 서버에서는 수의계약 요건과 근거 조문을 확인할 수 없었습니다.

- 법령 검색 도구(kr_law_search)는 국가법령정보센터 Open API 사용자 ID(OC)가 필요하다는 응답을 주었고, 키 없이는 조문을 가져올 수 없었습니다. 이 서버는 키를 대신 제공하지 않는다고 밝혔습니다. 저는 사용자가 준 키가 없어서 인증을 우회하지 않았습니다.
- 라우터(ask_pipeworx)도 이 질문을 어떤 도구에도 매칭하지 못했습니다(no_match). 라우터가 적은 "국가계약법 시행령 제26조 등"이라는 표현은 라우터가 적은 문구일 뿐 도구로 확인된 조문이 아닙니다.

따라서 수의계약 가능 사유와 조문 번호는 이 서버의 근거로는 답할 수 없습니다. 이 답을 채우려면 키를 제공받아 재조회하거나, 국가법령정보센터에서 직접 확인해야 합니다.

### 근거로 쓴 응답 발췌

```
{"error":"tool_error","message":"Korea Law kr_law_search requires an API key. Pass it via _apiKey — your own OC (Open API user id) from https://open.law.go.kr/LSO/main.do (로그인 -> OPEN API -> OPEN API 신청). Registration requires Korean real-name verification (Korean mobile or i-PIN); Pipeworx never substitutes a platform key for this pack — none exists.
"error_class":"auth_required"
{"error":"no_match","filter_gap":"legal authority: 국가계약법 시행령 제26조 등 수의계약 근거 조문 — no listed tool covers Korean legislation or legal doctrine; a Korean law database (국가법령정보센터) lookup would be required"
```

---

## 질문 2: 도로교통법에서 음주운전 처벌 기준이 지금 어떻게 돼 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_law_search | `{"query":"도로교통법"}` | 인증 요구 오류(auth_required), 법령 목록 없음. 재호출에서 rc=1 확인 |
| 2 | kr_law_search | `{"query":"도로교통법"}` | 같은 인증 요구 오류, rc=1 |
| 3 | ask_pipeworx | `{"question":"도로교통법 음주운전 처벌 기준"}` | no_match(매칭 도구 없음), 응답은 받음, rc=0 |

### 답변

이 서버에서는 도로교통법 음주운전 처벌 기준을 확인할 수 없었습니다. 현재 기준을 말씀드릴 수 없습니다.

- 법령 검색(kr_law_search)과 조문 조회(kr_law_article)는 키가 있어야 합니다. 키 없이는 법령 본문을 가져올 수 없었습니다.
- 라우터(ask_pipeworx)는 이 질문을 어떤 도구에도 매칭하지 못했고, 서버의 설명에 따르면 이 서버에는 한국 법령을 다루는 도구가 없습니다.

현행 처벌 수치는 국가법령정보센터(law.go.kr)의 도로교통법 현행 조문에서 직접 확인해 주십시오.

### 근거로 쓴 응답 발췌

```
{"error":"tool_error","message":"Korea Law kr_law_search requires an API key. Pass it via _apiKey — your own OC (Open API user id) from https://open.law.go.kr/LSO/main.do (로그인 -> OPEN API -> OPEN API 신청).
"error_class":"auth_required"
{"error":"no_match","message":"Sorry — we could not match that question to a source. ... That is a gap on our side rather than a statement about whether the information exists.
Detail: The question asks for the legal penalty standards for drunk driving under Korea's Road Traffic Act — a question about Korean statutory law, and no listed tool covers Korean statutes (de_statute is Delaware-only, dart_search_filings is corporate disclosures, and the rest are unrelated datasets).
```

---

완료 pipeworx-kr-law r1
