# io.github.Houski/property-data

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 호출 주소 `https://www.houski.ca/mcp`.
> **2·3회차를 묻지 않았다** — 데이터 도구가 api_key를 요구했고 필드 설명 도구만 응답했다 — 1회차에서 멈췄다. 판정은 grades/의 해당 서버 항목에 있다.


---

# 1회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | field_list | `{"filter": "Seoul"}` | 필드 이름에 'Seoul'이 없다는 안내만 옴, rc=1 |
| 2 | location_endpoint | `{"api_key": ""}` | API 키 형식 오류로 거절(400, "UUIDv4 format is incorrect"), 지역 데이터 없음, rc=1 |
| 3 | field_list | `{"filter": "sale"}` | 매매 관련 필드 목록 반환(estimate_sale_price 등), rc=0 |

### 답변

이 서버로는 강남구 아파트 실거래가를 답할 수 없습니다.

- 서버 도구 목록에 서울·강남구를 특정하는 항목이 확인되지 않았습니다. 필드 이름에 'Seoul'을 넣어 조회하면 아무것도 나오지 않았습니다.
- 지역 계층을 받아 보려는 location_endpoint는 API 키가 필요한데, 키 없이 호출하니 형식 오류로 거절됐습니다. 그래서 지역 범위를 끝까지 확인하지 못했습니다.
- 매매 관련 필드는 `estimate_sale_price`(추정 매매가)·`estimate_sale_price_per_sq_m`(㎡당 추정가) 등 추정값입니다. 실거래 신고가가 아니므로 "실거래가"로 답하면 안 됩니다.
- 도구 설명상 국가·주(state) 단위 구조입니다. 한국 데이터가 있는지는 도구로 확인되지 않았습니다.

요즘 시세 흐름이나 실거래 동향은 이 서버로는 확인할 수 없습니다.

### 근거로 쓴 응답 발췌

```
No field name contains 'Seoul'. Call field_list with no filter to see every field.
The property API refused the call with status 400: {"cache_hit":false,"cost_cents":0.0,"data":{"flat":[],"nested":{"countries":[]}},"error":"Invalid API key. UUIDv4 format is incorrect.","is_flat":false,"is_nested":false,"price_quote":false,"result_total":0,"time_ms":0}
estimate_sale_date_listed
estimate_days_on_market_until_sale
demographic_employment_industries_wholesale_trade_percent
demographic_employment_occupations_sales_and_service_occupations_percent
estimate_sale_date_sold
estimate_sale_price
for_sale
is_judicial_sale
estimate_sale_price_per_sq_m
```

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | field_list | `{"filter": "auction"}` | 필드 이름에 'auction'이 없다는 안내만 옴, rc=1 |
| 2 | field_detail | `{"fields": "is_judicial_sale"}` | 법원 강제 절차 여부(boolean) 필드 설명 반환, rc=0 |

### 답변

이 서버로는 서울 경매 물건이나 유찰 횟수를 확인할 수 없습니다.

- 경매 관련 필드 이름이 없습니다. 유찰 횟수, 최저매각가, 매각기일 같은 항목은 서버에 없습니다.
- 가장 가까운 필드는 `is_judicial_sale`(법원 강제 절차로 팔리는지 여부, true/false)입니다. 이 필드는 "그 물건이 경매인지"만 알려주고, 유찰 이력이나 서울 지역 필터는 주지 않습니다.
- 실제 물건 목록을 받으려면 API 키가 필요하지만, 키가 없어서 조회 자체를 하지 못했습니다.

유찰 많은 서울 아파트는 이 서버로는 확인할 수 없습니다.

### 근거로 쓴 응답 발췌

```
No field name contains 'auction'. Call field_list with no filter to see every field.
Field: is_judicial_sale
Type: boolean
Accepted filter values: false (No), true (Yes)
Source column: None, so the exclude parameter passes this field through untouched
Filterable: true
Price per home returned: $0.001
Description: Indicates whether the property is being sold through a court-ordered legal process, typically involving foreclosure.
```
