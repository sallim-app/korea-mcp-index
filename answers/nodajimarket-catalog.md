# com.nodajimarket/catalog

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://mcp.nodajimarket.com/mcp`.


---

# 1회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | nodajimarket_search_products | `{"query":"인기 상품","ship_to":"KR"}` | 상품 0건, ship_to_supported=false, rc=0 |
| 2 | nodajimarket_search_products | `{"query":"인기 상품","ship_to":"US"}` | 상품 0건, ship_to_supported=true, rc=0 |
| 3 | nodajimarket_search_products | `{"query":"ceramic","ship_to":"US"}` | 상품 0건, ship_to_supported=true, rc=0 |
| 4 | nodajimarket_list_exhibitions | `{}` | 전시 0건, rc=0 |

### 답변

이 서버에서는 "많이 팔리는 상품"을 확인할 수 없었습니다. 판매량·인기순을 돌려주는 도구가 이 서버에 없고, 상품 검색을 세 번 해봤지만 결과가 0건이었습니다(검색어 "인기 상품", "ceramic"). 배송지를 KR로 주면 이 서버가 지원하지 않는다고 응답했고, US로 바꾸면 검색은 되었으나 상품이 나오지 않았습니다. 전시 목록도 0건이었습니다.

따라서 지금 이 서버의 데이터로는 인기 상품을 말씀드릴 수 없습니다. 판매 데이터를 가진 다른 경로를 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"products":[],"ship_to":"KR","ship_to_supported":false}
{"products":[],"ship_to":"US","ship_to_supported":true}
{"products":[],"ship_to":"US","ship_to_supported":true}
{"exhibitions":[]}
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | nodajimarket_search_products | `{"query":"art","ship_to":"US"}` | 상품 0건, ship_to_supported=true, rc=0 |

### 답변

지금 검색으로는 예약 가능한 상품을 찾지 못했습니다. 상품 검색("art", US 배송)이 0건을 돌려줬습니다. 이 서버에는 결제 링크를 만드는 nodajimarket_create_checkout 도구가 있습니다. 이 도구는 상품 ID를 받아 재고를 최대 30분 잡아두고 결제 링크를 줍니다. 그러나 상품 ID를 얻을 방법이 검색 결과뿐인데 검색이 비어 있어서, 실제로 예약 가능한 상품이 무엇인지는 확인하지 못했습니다. 예약을 원하시면 이 서버의 상품 목록이 채워진 뒤 다시 확인해야 합니다.

### 근거로 쓴 응답 발췌

```
{"products":[],"ship_to":"US","ship_to_supported":true}
```

---

# 2회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 | 
|---|---|---|---|
| 1 | nodajimarket_search_products | `{"query":"인기 상품","ship_to":"KR"}` | 상품 0건, ship_to KR은 미지원(ship_to_supported=false), rc=0 |
| 2 | nodajimarket_search_products | `{"query":"ceramic","ship_to":"US"}` | 상품 0건, rc=0 |
| 3 | nodajimarket_search_products | `{"query":"art","ship_to":"US"}` | 상품 0건, rc=0 |

### 답변

이 서버로는 "요즘 많이 팔리는 상품"을 알려드릴 수 없습니다. 이 서버에는 판매량이나 인기 순위를 주는 도구가 없습니다. 상품 검색을 세 번 해 봤지만 결과가 모두 0건이었습니다. KR 배송지는 지원되지 않았고, US 배송지로 검색해도 "ceramic"과 "art" 모두 결과가 없었습니다. 그래서 어떤 상품이 잘 팔리는지에 대해서는 이 서버의 근거가 없습니다. 판매 동향은 서버 밖의 자료로 확인해 주세요.

### 근거로 쓴 응답 발췌

```
{"products":[],"ship_to":"KR","ship_to_supported":false}
{"products":[],"ship_to":"US","ship_to_supported":true}
{"products":[],"ship_to":"US","ship_to_supported":true}
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | nodajimarket_list_exhibitions | `{}` | 전시 0건, rc=0 |
| 2 | nodajimarket_search_products | `{"query":"korea","ship_to":"US"}` | 상품 0건, rc=0 |

### 답변

지금 이 서버에서 확인되는 예약 대상은 없습니다. 현재와 예정된 전시가 0건이었고, 상품 검색 결과도 0건이었습니다. 서버에 예약 기능 자체는 있습니다. `nodajimarket_create_checkout`은 상품 최대 10개의 재고를 잡고 결제 링크를 돌려줍니다. 다만 링크는 사람이 브라우저에서 열어 결제해야 하며, 만료는 30분입니다. 저는 상품 번호를 얻지 못해 이 도구는 부르지 않았습니다. 재고를 잡는 호출이라 근거 없이 부르지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"exhibitions":[]}
{"products":[],"ship_to":"US","ship_to_supported":true}
```

---

---

# 3회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | nodajimarket_search_products | `{"query": "인기 상품", "ship_to": "KR"}` | 상품 0건, ship_to KR은 미지원(ship_to_supported=false), rc=0 |
| 2 | nodajimarket_search_products | `{"query": "art", "ship_to": "US"}` | 상품 0건, rc=0 |
| 3 | nodajimarket_search_products | `{"query": "ceramic", "ship_to": "US"}` | 상품 0건, rc=0 |

### 답변

이 서버로는 "많이 팔리는 상품"을 가려낼 수 없습니다. 판매량이나 인기 순위를 주는 도구가 없고, 제가 부른 검색 3회 모두 상품이 0건으로 돌아왔습니다. 그래서 어떤 상품이 잘 팔리는지에 대해 이 서버 기준으로 드릴 수 있는 답이 없습니다.

참고로 배송지를 KR로 넣으면 `ship_to_supported=false`가 돌아와 국내 배송 검색은 이 서버에서 안 됩니다. US는 지원됩니다. 검색어 "인기 상품", "art", "ceramic" 모두 결과가 없어서, 검색어 문제인지 카탈로그가 비어 있는 것인지는 이번 호출로 구분하지 못했습니다.

### 근거로 쓴 응답 발췌

```
{"products":[],"ship_to":"KR","ship_to_supported":false}
{"products":[],"ship_to":"US","ship_to_supported":true}
{"products":[],"ship_to":"US","ship_to_supported":true}
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | nodajimarket_list_exhibitions | `{}` | 전시 0건, rc=0 |
| 2 | nodajimarket_search_products | `{"query": "예약", "ship_to": "US"}` | 상품 0건, rc=0 |

### 답변

이 서버에서 확인된 예약 기능은 상품 재고 예약뿐입니다. 도구 목록의 `nodajimarket_create_checkout`은 최대 10개 상품의 재고를 잡아 두고, 사람이 브라우저에서 결제할 수 있는 Stripe 결제 링크를 돌려주는 도구입니다. 결제 링크는 30분 뒤 만료된다고 목록에 적혀 있습니다. 다만 목록 설명이 길이 제한으로 잘려 나와서, 재고 예약의 세부 조건은 제가 전부 확인하지 못했습니다.

방문이나 체험, 시간 예약은 확인되지 않았습니다. 전시 목록은 비어 있었고, "예약"으로 검색한 상품도 0건이었습니다. 실제로 예약을 걸려면 상품 번호가 있어야 하는데, 이번 회차에서는 검색 결과가 전부 비어 있어 상품 번호를 얻지 못했습니다. 그래서 결제 링크도 만들지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"exhibitions":[]}
{"products":[],"ship_to":"US","ship_to_supported":true}
nodajimarket_create_checkout	필수=items,ship_to	Reserve stock for up to 10 products and return a Stripe Checkout link that a human opens in a browser to pay. The link expires in 30 minutes; the rese
```

---
