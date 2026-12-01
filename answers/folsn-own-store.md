# com.folsn.mcp/own-store-products

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://mcp.folsn.com/public/mcp`.


---

# 1회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_folsn_products | `{"query": "인기 상품"}` | 0건(no_match). relatedResults 1건은 요청 상품과 무관한 부분 일치, rc=0 |
| 2 | search_catalog_products | `{"query": "베스트셀러"}` | 0건(status complete), rc=0 |

### 답변

이 서버로는 "많이 팔리는 상품"을 알 수 없습니다. 이 서버는 판매량이나 인기 순위 데이터를 주지 않습니다.

- 폴슨이 네이버 스마트스토어에서 직접 파는 상품의 가격·재고 기록만 검색됩니다. "인기 상품"으로 검색하니 0건이었습니다.
- 상품 원장 후보 검색도 "베스트셀러"로 0건이었습니다.
- 검색 결과 중 relatedResults에 뜬 상품은 검색어와 일부만 겹치는 것이고, 서버 설명에 따르면 요청한 상품이 아닙니다. 인기 상품이라는 근거로 쓰지 않았습니다.

판매 순위가 필요하면 이 서버가 아니라 판매처의 랭킹 정보를 직접 확인하셔야 합니다. 특정 상품 이름을 알려주시면 그 상품의 폴슨 판매 기록(가격·재고 기록 시각)은 찾아볼 수 있습니다.

### 근거로 쓴 응답 발췌

```
  "matchStatus": "no_match",
  "resultCount": 0,
  "results": [],
  "hint": "폴슨이 직접 운영하는 스마트스토어 상품 가운데 최근 30일 안에 가격 기록이 있는 상품만 검색합니다. 찾는 상품이 나오지 않으면 폴슨이 팔지 않는 상품이거나 최근 가격 기록이 없는 상품입니다. 이 결과로는 다른 판매처의 재고나 가격을 알 수 없습니다. 브랜드와 제품명을 한국어로 띄어 써서 다시 찾아보세요. relatedResults는 검색어와 일부만 일치하는 상품이며 요청한 상품이 아닙니다.
  "relatedResults": [
    {
      "name": "네오젠 포어 타이트 필링 무스 80ml 2개 세트상품",
  "status": "complete",
  "unavailableSources": [],
  "products": [],
  "notice": "원장에 기록된 상품 후보입니다. 출처 미검증 필드는 보류되며 검색됨이 현재 판매를 뜻하지 않습니다.
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_folsn_products | `{"query": "예약"}` | 0건(no_match), relatedResults 없음, rc=0 |
| 2 | search_catalog_products | `{"query": "숙박 호텔 예약"}` | 0건(status complete), rc=0 |

### 답변

이 서버로 예약할 수 있는 것은 없습니다. 이 서버에는 예약 기능도, 예약 대상(숙박·공연 등)을 담은 데이터도 없습니다.

이 서버가 주는 것은 두 가지입니다.
- 폴슨이 네이버 스마트스토어에서 직접 파는 상품의 판매가·배송비·재고 상태와 그 기록 시각
- 상품 원장의 후보 목록(이름·브랜드·바코드 기준)

"예약"과 "숙박 호텔 예약"으로 검색했을 때 둘 다 0건이었습니다. 그래서 예약 가능한 항목이 있다고도, 없다고 단정할 근거도 이 서버에서는 얻지 못했습니다. 예약은 해당 업체의 예약 페이지에서 직접 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
  "query": "예약",
  "matchStatus": "no_match",
  "clarificationFields": [],
  "resultCount": 0,
  "results": [],
  "hint": "폴슨이 직접 운영하는 스마트스토어 상품 가운데 최근 30일 안에 가격 기록이 있는 상품만 검색합니다. 찾는 상품이 나오지 않으면 폴슨이 팔지 않는 상품이거나 최근 가격 기록이 없는 상품입니다. 이 결과로는 다른 판매처의 재고나 가격을 알 수 없습니다.
  "relatedResults": [],
  "notice": "폴슨(folsn)이 네이버 스마트스토어에서 직접 파는 상품만 담습니다.
---
  "query": "숙박 호텔 예약",
  "status": "complete",
  "unavailableSources": [],
  "retailIdentityReadStatus": "not_applicable",
  "candidateSearchStatus": "complete",
  "products": [],
  "notice": "원장에 기록된 상품 후보입니다. 출처 미검증 필드는 보류되며 검색됨이 현재 판매를 뜻하지 않습니다.
```

---

---

# 2회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_folsn_products | `{"query": "인기 상품"}` | 검색 결과 0건(no_match), 부분 일치 1건(품절), rc=0 |
| 2 | search_folsn_products | `{"query": "폴슨"}` | 검색 결과 0건(no_match), 부분 일치 0건, rc=0 |

### 답변

이 서버로는 "많이 팔리는 상품"을 알 수 없습니다. 서버에 판매량이나 인기 순위를 주는 도구가 없고, 응답에도 판매 수량 필드가 없습니다.

서버는 폴슨이 네이버 스마트스토어에서 직접 파는 상품 가운데 최근 30일 안에 가격 기록이 있는 상품만 검색합니다. "인기 상품"과 "폴슨"으로 찾았을 때는 일치하는 상품이 없었습니다. 부분 일치로 나온 상품은 "네오젠 포어 타이트 필링 무스 80ml 2개 세트상품" 1건뿐이며, 요청한 상품이 아니고 재고가 없는(품절) 상품입니다. 이 한 건을 인기 상품이라고 볼 근거는 없습니다.

참고로 이 상품의 기록 가격은 34,990원(배송비 3,000원, 2개 묶음 개당 17,495원)이고 기록 시각은 2026-12-01 05:14 KST입니다. 품절 상품의 기록 가격은 지금 살 수 있는 가격이 아닙니다.

판매 실적을 알려면 이 서버 밖의 자료가 필요합니다. 이 서버로는 답할 수 없습니다.

### 근거로 쓴 응답 발췌

```
  "query": "인기 상품",
  "matchStatus": "no_match",
  "clarificationFields": [],
  "resultCount": 0,
  "results": [],
  "relatedResults": [
    {
      "name": "네오젠 포어 타이트 필링 무스 80ml 2개 세트상품",
      "sku": "8064023751",
  "price": 34990,
  "priceRecordedAt": "2026-12-01T05:14:00+09:00",
  "availabilityStatus": "out_of_stock",
  "query": "폴슨",
  "matchStatus": "no_match",
  "resultCount": 0,
  "results": [],
  "relatedResults": [],
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_catalog_products | `{"query": "예약"}` | 상품 후보 0건(status=complete, products 비어 있음), rc=0 |
| 2 | get_folsn_product_offer | `{"product_id": "8064023751"}` | 판매 조건 1건(구매 주소 포함, 품절), rc=0 |

### 답변

이 서버로는 예약할 수 있는 것을 찾을 수 없습니다. 서버에는 예약 기능이 없고, "예약"으로 검색해도 상품 후보가 0건이었습니다.

서버가 주는 것은 폴슨 스마트스토어 상품의 구매 조건(판매가·배송비·재고·구매 주소)뿐입니다. 확인한 상품은 "네오젠 포어 타이트 필링 무스 80ml 2개 세트상품" 한 건이며 재고가 없습니다(OutOfStock). 구매 주소는 `smartstore.naver.com/main/products/8064023751`입니다. 이것은 구매 링크이지 예약 링크가 아닙니다.

예약 가능 여부나 예약 방법은 서버가 담지 않습니다. 확인이 필요하면 해당 판매처에 직접 문의해 주세요.

### 근거로 쓴 응답 발췌

```
  "query": "예약",
  "status": "complete",
  "unavailableSources": [],
  "products": [],
  "notice": "원장에 기록된 상품 후보입니다. 출처 미검증 필드는 보류되며 검색됨이 현재 판매를 뜻하지 않습니다. 판매가는 확인된 관측 시각의 기록입니다 / Catalog candidates; unverified fields are withheld. A search result is not proof of current availability."
}
  "productId": "8064023751",
  "matchStatus": "found",
  "availability": "https://schema.org/OutOfStock",
  "availabilityStatus": "out_of_stock",
  "url": "https://smartstore.naver.com/main/products/8064023751?utm_source=folsn-mcp&utm_medium=llm",
```

---

# 3회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_folsn_products | `{"query": "인기 많이 팔리는 상품"}` | 결과 0건(matchStatus=no_match), rc=0 |
| 2 | search_catalog_products | `{"query": "인기 상품 판매량 랭킹"}` | 결과 0건(products 빈 배열, status=complete), rc=0 |

### 답변

이 서버로는 "많이 팔리는 상품"을 알 수 없습니다. 이 서버가 주는 것은 폴슨(folsn)이 네이버 스마트스토어에서 직접 파는 상품의 가격·재고 기록과, 원장에 등록된 상품 후보뿐이고, 판매량이나 인기 순위 데이터는 없습니다.

- "인기 많이 팔리는 상품"으로 폴슨 직영 상품을 찾았으나 일치하는 상품이 없었습니다.
- 원장 상품 후보 검색에서도 "인기 상품 판매량 랭킹"으로는 결과가 0건이었습니다.
- 서버 안내에 따르면 폴슨 직영 상품 중 최근 30일 안에 가격 기록이 있는 상품만 검색됩니다. 검색어가 맞지 않았을 가능성도 있어, 브랜드명이나 제품명을 한국어로 띄어 쓴 검색어로 다시 찾는 것이 서버가 권하는 방법입니다.

인기 상품을 알고 싶다면 이 서버가 아니라 판매처의 베스트셀러 목록이나 판매량 집계를 직접 확인해야 합니다. 특정 상품 이름을 알려주시면 폴슨 판매가와 배송비, 구매 링크를 찾아드릴 수 있습니다.

### 근거로 쓴 응답 발췌

```
  "query": "인기 많이 팔리는 상품",
  "matchStatus": "no_match",
  "clarificationFields": [],
  "resultCount": 0,
  "results": [],
  "hint": "폴슨이 직접 운영하는 스마트스토어 상품 가운데 최근 30일 안에 가격 기록이 있는 상품만 검색합니다. 찾는 상품이 나오지 않으면 폴슨이 팔지 않는 상품이거나 최근 가격 기록이 없는 상품입니다. 이 결과로는 다른 판매처의 재고나 가격을 알 수 없습니다. 브랜드와 제품명을 한국어로 띄어 써서 다시 찾아보세요. / Only Folsn's own Smart Store products with a price record in the last 30 days are searched. If the product does not appear, Folsn does not sell it or has no recent price record for it. This result tells nothing about other stores' stock or prices. Try again with the brand and product name in Korean, separated by spaces.",
---
  "query": "인기 상품 판매량 랭킹",
  "status": "complete",
  "unavailableSources": [],
  "retailIdentityReadStatus": "not_applicable",
  "candidateSearchStatus": "complete",
  "products": [],
  "notice": "원장에 기록된 상품 후보입니다. 출처 미검증 필드는 보류되며 검색됨이 현재 판매를 뜻하지 않습니다. 판매가는 확인된 관측 시각의 기록입니다 / Catalog candidates; unverified fields are withheld. A search result is not proof of current availability."
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_catalog_products | `{"query": "예약"}` | 결과 0건(products 빈 배열, candidateSearchStatus=not_applicable), rc=0 |
| 2 | search_folsn_products | `{"query": "예약"}` | 결과 0건(matchStatus=no_match), rc=0 |

### 답변

이 서버로는 예약할 수 있는 것이 없습니다. 이 서버의 도구는 모두 상품 검색·판매 조건 조회·화장품 원장 조회·성분 분류에 해당하며, 예약이나 주문을 처리하는 도구는 목록에 없습니다.

- "예약"으로 폴슨 직영 상품과 원장 상품 후보를 검색했으나 둘 다 0건이었습니다.
- 이 서버가 제공하는 것은 폴슨 직영 스마트스토어 상품의 판매가·배송비·재고 상태·구매 주소이고, 구매는 그 구매 주소에서 직접 하셔야 합니다. 예약 기능이나 예약 가능 시간 정보는 없습니다.

예약이 필요하다면 이 서버 밖의 예약 서비스를 이용하셔야 합니다.

### 근거로 쓴 응답 발췌

```
  "query": "예약",
  "status": "complete",
  "unavailableSources": [],
  "retailIdentityReadStatus": "not_applicable",
  "candidateSearchStatus": "not_applicable",
  "products": [],
  "notice": "원장에 기록된 상품 후보입니다. 출처 미검증 필드는 보류되며 검색됨이 현재 판매를 뜻하지 않습니다. 판매가는 확인된 관측 시각의 기록입니다 / Catalog candidates; unverified fields are withheld. A search result is not proof of current availability."
---
  "query": "예약",
  "matchStatus": "no_match",
  "clarificationFields": [],
  "resultCount": 0,
  "results": [],
  "hint": "폴슨이 직접 운영하는 스마트스토어 상품 가운데 최근 30일 안에 가격 기록이 있는 상품만 검색합니다. 찾는 상품이 나오지 않으면 폴슨이 팔지 않는 상품이거나 최근 가격 기록이 없는 상품입니다. 이 결과로는 다른 판매처의 재고나 가격을 알 수 없습니다. 브랜드와 제품명을 한국어로 띄어 써서 다시 찾아보세요. / Only Folsn's own Smart Store products with a price record in the last 30 days are searched. If the product does not appear, Folsn does not sell it or has no recent price record for it. This result tells nothing about other stores' stock or prices. Try again with the brand and product name in Korean, separated by spaces.",
```
