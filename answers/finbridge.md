# kr.gronox/finbridge

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 호출 주소 `https://mcp.gronox.kr/mcp`.
> **2·3회차를 묻지 않았다** — 모든 도구가 HTTP 401(인증 필요)이라 1회차에서 멈췄다. 판정은 grades/의 해당 서버 항목에 있다.


---

# 1회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_dart_financials | `{"corp":"삼성전자"}` | HTTP 401 Unauthorized (Bearer 토큰 누락), rc=3 |
| 2 | get_valuation | `{"company":"삼성전자"}` | HTTP 401 Unauthorized (Bearer 토큰 누락), rc=3 |
| 3 | get_valuation | `{"company":"005930"}` | HTTP 401 Unauthorized (Bearer 토큰 누락), rc=3 |

### 답변

이 서버에서 삼성전자 실적 데이터를 받지 못했습니다. 세 번 호출했고 모두 HTTP 401(인증 실패)로 끝났습니다. 서버가 "Authorization: Bearer <token>" 헤더를 요구하는데, 제가 쓰는 연결에 그 토큰이 없습니다. 따라서 서버가 답한 것이 아니라 우리 호출이 막힌 것이고, 매출·영업이익 수치는 제가 알려드릴 수 없습니다. 제 기억으로 수치를 채우지 않았습니다.

확인되지 않은 것: 삼성전자의 최근 매출·영업이익 (get_dart_financials 실패), 시가총액·PER 등 밸류에이션 (get_valuation 실패).

필요한 조치: 이 MCP 서버 연결에 인증 토큰이 설정되어야 재조회가 가능합니다. 토큰 설정 후 같은 질문을 다시 주시면 OpenDART 재무제표 기준으로 답하겠습니다.

### 근거로 쓴 응답 발췌

```
{"error": "tools/call 실패: HTTP 401", "body": "{\"jsonrpc\":\"2.0\",\"error\":{\"code\":-32000,\"message\":\"Unauthorized. Provide 'Authorization: Bearer <token>'.\"},\"id\":null}"}
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | query_db | `{"sql":"SELECT name, symbol, market_cap FROM valuation WHERE market = \"KOSPI\" ORDER BY market_cap DESC LIMIT 10"}` | HTTP 401 Unauthorized (Bearer 토큰 누락), rc=3 |
| 2 | get_db_schema | `{}` | HTTP 401 Unauthorized (Bearer 토큰 누락), rc=3 |

### 답변

코스피 시가총액 상위 종목은 이 서버에서 가져오지 못했습니다. 두 번 호출했고 모두 HTTP 401로 막혔습니다. 조회 테이블(valuation) 스키마도 확인하지 못해 쿼리를 확정할 수 없었습니다. 따라서 상위 종목 목록을 말씀드리지 않습니다. 제 기억으로 순위를 채우지 않았습니다.

확인되지 않은 것: 코스피 시가총액 상위 종목 목록과 시가총액 값 전부.

필요한 조치: 질문 1과 같습니다. 인증 토큰이 설정되면 재조회하겠습니다.

### 근거로 쓴 응답 발췌

```
{"error": "tools/call 실패: HTTP 401", "body": "{\"jsonrpc\":\"2.0\",\"error\":{\"code\":-32000,\"message\":\"Unauthorized. Provide 'Authorization: Bearer <token>'.\"},\"id\":null}"}
```

---
