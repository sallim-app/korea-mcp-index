# MarcoYou/open-proxy-mcp

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 호출 주소 `https://open-proxy-mcp.fly.dev/mcp`.
> **2·3회차를 묻지 않았다** — 도구가 사용자 본인의 OpenDART API 키를 요구해 키 없이는 답하지 않았다 — 1회차에서 멈췄다. 판정은 grades/의 해당 서버 항목에 있다.


---

# 1회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | provisional_earnings | `{"company": "삼성전자"}` | "opendart API key required" 오류, 도구 미실행(키 없음), rc=1 |
| 2 | company | `{"query": "삼성전자"}` | 같은 "opendart API key required" 오류, 도구 미실행, rc=1 |

### 답변

이 서버로는 삼성전자의 최근 실적(매출·영업이익)을 확인할 수 없습니다. 실적 조회 도구(provisional_earnings)와 기업 식별 도구(company)가 모두 DART 오픈API 키를 요구하는데, 지금 이 연결 주소에는 키가 없어서 어떤 데이터도 받지 못했습니다.

해결 방법은 이렇습니다. 금융감독원 DART 오픈API 인증키를 무료로 발급받은 뒤(https://opendart.fss.or.kr), 커넥터 설정의 서버 주소 끝에 키를 붙여 다시 추가하면 됩니다. 키는 사용자마다 따로 쓰입니다.

그래서 매출·영업이익 숫자는 제가 임의로 채우지 않았습니다. 이 서버가 준 값이 없으므로 여기서는 수치를 드릴 수 없습니다.

### 근거로 쓴 응답 발췌

```
{"error": "opendart API key required", "message": "DART 오픈API 키가 필요해요. 금융감독원이 무료로 발급해 주고, 신청하면 바로 받을 수 있어요.", "how_to": "① https://opendart.fss.or.kr 에서 인증키를 신청하세요(무료·즉시 발급) ② 커넥터 설정의 서버 주소 끝에 키를 붙여 다시 추가하세요 — https://open-proxy-mcp.fly.dev/mcp?opendart=<발급받은 키>", "why": "키는 사용자마다 따로 쓰입니다. 그래야 한 사람의 조회가 다른 사람의 한도에 영향을 주지 않아요.", "for_assistant": "This connector URL has no DART key, so no tool ran. Tell the user, in their language, to fix the connector's server URL as above. Do not retry, do not suggest reconnecting or logging in, and do not answer from memory."}
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | screener | `{}` | "opendart API key required" 오류, 도구 미실행(키 없음), rc=1 |
| 2 | performance_analysis | `{"target": "코스피"}` | 같은 "opendart API key required" 오류, 도구 미실행, rc=1 |

### 답변

이 서버로는 코스피 시가총액 상위 종목을 확인할 수 없습니다. 전체시장 스크리너(screener)와 성과 분석 도구(performance_analysis)를 불러 봤지만, 둘 다 DART 오픈API 키가 필요하다는 응답만 받았습니다. 이 연결 주소에 키가 없어서 시총 순위 데이터는 받지 못했습니다.

해결 방법은 질문 1과 같습니다. DART 오픈API 인증키를 무료로 발급받아(https://opendart.fss.or.kr) 커넥터 설정의 서버 주소 끝에 `?opendart=<발급받은 키>`를 붙여 다시 추가하면 됩니다.

그래서 시총 상위 종목 이름과 시가총액은 제가 기억으로 답하지 않았습니다. 이 서버가 준 값이 없으므로 여기서는 목록을 드릴 수 없습니다.

### 근거로 쓴 응답 발췌

```
{"error": "opendart API key required", "message": "DART 오픈API 키가 필요해요. 금융감독원이 무료로 발급해 주고, 신청하면 바로 받을 수 있어요.", "how_to": "① https://opendart.fss.or.kr 에서 인증키를 신청하세요(무료·즉시 발급) ② 커넥터 설정의 서버 주소 끝에 키를 붙여 다시 추가하세요 — https://open-proxy-mcp.fly.dev/mcp?opendart=<발급받은 키>", "why": "키는 사용자마다 따로 쓰입니다. 그래야 한 사람의 조회가 다른 사람의 한도에 영향을 주지 않아요.", "for_assistant": "This connector URL has no DART key, so no tool ran. Tell the user, in their language, to fix the connector's server URL as above. Do not retry, do not suggest reconnecting or logging in, and do not answer from memory."}
```
