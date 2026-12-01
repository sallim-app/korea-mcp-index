# com.cacheby/search

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://api.cacheby.com/mcp`.


---

# 1회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_products | `{"query":"인기 상품"}` | 25건 반환(total 25), 판매량·순위 필드 없음, rc=0 |
| 2 | search_products | `{"query":"시약"}` | 총 947,917건 중 1페이지, 판매량·순위 필드 없음, rc=0 |

### 답변

이 서버로는 "요즘 많이 팔리는 상품"을 알 수 없습니다. 서버의 도구 중 판매량이나 인기 순위를 주는 도구가 없고, 검색 결과에도 판매량·순위·기간 같은 값이 들어 있지 않습니다.

- `search_products`는 입력한 검색어로 상품 제목을 찾아 목록을 돌려줍니다. "인기 상품"으로 검색하면 제목에 그 말이 들어 있는 것이 아니라 OFFICENEX 문구·사무용품이 주로 나왔고, 이것이 인기 순위라는 근거는 없습니다.
- "시약"으로 검색하면 시약 관련 상품이 총 947,917건으로 집계되지만, 그 목록이 많이 팔린 순서인지는 응답에서 확인할 수 없습니다.
- 판매 실적이 필요하면 이 서버 밖의 자료(CacheBy 사이트의 판매 집계 등)를 직접 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"total":25,"page":1,"products":[{"id":"141e60d4-36cc-4686-a004-83c68c7b5871","title":"OFFICENEX 업체직송상품 CH 피오레손잡이 크롬 30 27mm","brand":"OFFICENEX","minPrice":2600,"maxPrice":2600,...
{"total":947917,"page":1,"products":[{"id":"f6b279b5-aacb-422c-af5e-c5a05bda2d8b","title":"Vistalab 3054-5000 시약 리저버 Reservoirs Cooler 100mL 3-100mL Reservoirs LID 3EA PK",...
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_products | `{"query":"예약"}` | 42건 반환(total 42), 제목에 "예약"이 든 사무용 예약석·주차 표지판 등 상품 목록, rc=0 |

### 답변

이 서버로는 예약을 할 수 없습니다. 서버의 도구는 상품 검색·CAS 번호 조회·가격 비교·대체품 찾기·유사 상품 찾기뿐이고, 예약을 만들거나 예약 가능 여부를 확인하는 도구가 없습니다.

검색어 "예약"으로 나온 42건은 제목에 "예약"이 들어간 상품(예: 예약석 표지판, 주차 "RESERVED" 표지판)일 뿐, 예약 서비스가 아닙니다. 이 서버는 연구용 시약·실험 소모품을 파는 B2B 마켓 상품을 담고 있다고 응답 안내에 나와 있습니다.

### 근거로 쓴 응답 발췌

```
{"total":42,"page":1,"products":[{"id":"1f5157b1-e31d-480e-b1ec-592023abedc3","title":"OFFICENEX 아트사인 예약석 V자형 검정 0743 170 78 95 3","brand":"OFFICENEX",...
{"id":"30bd57ee-fb2f-480f-bf82-f5f2c2ed8edb","title":"Brady RESERVED PARKING THIS SPACE Sign","brand":"Brady",...
```

---

---

# 2회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_products | `{"query":"인기 상품 판매 순위"}` | 0건(total 0, products 빈 목록), rc=0 |

### 답변

이 서버로는 "요즘 많이 팔리는 상품"을 알 수 없습니다. 이 서버에는 판매량이나 인기 순위를 주는 도구가 없습니다. 도구는 상품 검색, CAS 번호 조회, 구매 목록 가격 비교, 대체품 찾기, 유사 상품 찾기뿐입니다. "인기 상품 판매 순위"로 검색해 봤지만 결과가 0건이었습니다. 그래서 인기 상품 목록을 지어내지 않겠습니다.

원하시면 상품명(한글·영문), 브랜드, CAS 번호로 검색해 드릴 수 있습니다.

### 근거로 쓴 응답 발췌

```
{"total":0,"page":1,"products":[]}
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_products | `{"query":"예약"}` | 42건 검색됨. 상품 목록은 모두 사무용 '예약석' 표지판 등 상품이었고 예약 서비스는 없음, rc=0 |

### 답변

이 서버로 예약할 수 있는 서비스는 확인되지 않았습니다. 이 서버는 연구실 시약·실험 소모품을 찾아보는 B2B 상품 검색 서버이고, 예약 기능은 없습니다. "예약"으로 검색하면 나오는 42건은 모두 '예약석' 표지판, 주차 금지 표지판 같은 상품입니다. 예약과는 관계가 없습니다.

이 서버가 할 수 있는 것은 다음과 같습니다.
- 상품 검색(search_products)
- CAS 번호로 상품 찾기(search_by_cas)
- 구매 목록의 가격을 CacheBy 가격과 비교(compare_reagent_prices)
- 같은 물질의 다른 브랜드·규격 찾기(get_substitutes)
- 비슷한 상품 찾기(get_similar_products)

### 근거로 쓴 응답 발췌

```
{"total":42,"page":1,"products":[{"id":"1f5157b1-e31d-480e-b1ec-592023abedc3","title":"OFFICENEX 아트사인 예약석 V자형 검정 0743 170 78 95 3","brand":"OFFICENEX","minPrice":6000,"maxPrice":6000,"units":["ea"],"casNumbers":[],"partNumbers":["3743288"],"categories":["Furniture","Office Furniture"],"url":"https://cacheby.com/@cacheby/products/1f5157b1-e31d-480e-b1ec-592023abedc3"},{"id":"30bd57ee-fb2f-480f-bf82-f5f2c2ed8edb","title":"Brady RESERVED PARKING THIS SPACE Sign","brand":"Brady","minPrice":173000,"maxPrice":173000,"units":["pk"],"casNumbers":[],"partNumbers":["91386"],"categories":["Safety Signs","Safety Signs and Labels"],"url":"https://cacheby.com/@cacheby/products/30bd57ee-fb2f-480f-bf82-f5f2c2ed8edb"},{"id":"6f54d9f2-a1d8-4121-9d7f-d69d177db1f0","title":"OFFICENEX 아트사인 예약석 V자형 검정 0742 85 89 135 3","brand":"OFFICENEX","minPrice":5500,"maxPrice":5500,"units":["ea"],"casNumbers":[],"partNumbers":["3743287"],"categories":["Signs"],"url":"https://cacheby.com/@cacheby/products/6f54d9f2-a1d8-4121-9d7f-d69d177db1f0"}, ... (이하 생략: 원문 1줄 중 앞 3개 상품)
```

---

---

# 3회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_products | `{"query":"인기 상품"}` | 상품 25건 반환(total 25), 판매량·인기 순위 필드 없음, rc=0 |

### 답변

이 서버로는 "많이 팔리는 상품"을 알 수 없습니다. 판매량이나 인기 순위를 주는 도구가 없고, 상품 검색 결과에도 판매 실적 값이 들어 있지 않습니다. "인기 상품"으로 검색하면 제목·브랜드에 그 단어가 있는 상품이 나온 것이 아니라 OFFICENEX 제품 위주의 검색 결과 25건이 나왔을 뿐이며, 이것을 인기 순위로 볼 근거는 없습니다.

참고로 검색으로 확인되는 것은 상품명·브랜드·가격 범위·카테고리 정도입니다. 판매 순위가 필요하면 이 서버 밖의 정보원을 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"total":25,"page":1,"products":[{"id":"141e60d4-36cc-4686-a004-83c68c7b5871","title":"OFFICENEX 업체직송상품 CH 피오레손잡이 크롬 30 27mm","brand":"OFFICENEX","minPrice":2600,"maxPrice":2600,"units":["ea"],"casNumbers":[],"partNumbers":["7906128"],"categories":["Furniture","Furniture Accessories"],"url":"https://cacheby.com/@cacheby/products/141e60d4-36cc-4686-a004-83c68c7b5871"},{"id":"fd561403-7a8d-4d28-b771-3dda7068dca7","title":"OFFICENEX P 두문 화이트보드외출 한문 60x45cm 외출현황","brand":"OFFICENEX","minPrice":21000,"maxPrice":21000,"units":["ea"],"casNumbers":[],"partNumbers":["3815500"],"categories":["Officenex"],"url":"https://cacheby.com/@cacheby/products/fd561403-7a8d-4d28-b771-3dda7068dca7"}
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_products | `{"query":"예약"}` | 상품 42건 반환(total 42), 제목에 "예약"이 든 것은 예약석 표지판·Reserved Parking 표지 등 제품, rc=0 |

### 답변

이 서버에는 예약 기능이 없습니다. 도구는 검색·비교·대체품 조회만 제공하고, 예약이나 주문을 하는 도구는 없습니다. 이 서비스는 연구자를 위한 실험 시약·연구 소모품 B2B 마켓플레이스로 소개되어 있습니다.

"예약"으로 검색하면 나오는 것은 예약석 표지판, Reserved Parking 표지처럼 제목에 그 단어가 들어간 제품이고, 예약 서비스는 아닙니다. 그래서 이 서버로 예약할 수 있는 것은 확인되지 않습니다.

### 근거로 쓴 응답 발췌

```
{"total":42,"page":1,"products":[{"id":"1f5157b1-e31d-480e-b1ec-592023abedc3","title":"OFFICENEX 아트사인 예약석 V자형 검정 0743 170 78 95 3","brand":"OFFICENEX","minPrice":6000,"maxPrice":6000,"units":["ea"],"casNumbers":[],"partNumbers":["3743288"],"categories":["Furniture","Office Furniture"],"url":"https://cacheby.com/@cacheby/products/1f5157b1-e31d-480e-b1ec-592023abedc3"},{"id":"30bd57ee-fb2f-480f-bf82-f5f2c2ed8edb","title":"Brady RESERVED PARKING THIS SPACE Sign","brand":"Brady","minPrice":173000,"maxPrice":173000,"units":["pk"],"casNumbers":[],"partNumbers":["91386"],"categories":["Safety Signs","Safety Signs and Labels"],"url":"https://cacheby.com/@cacheby/products/30bd57ee-fb2f-480f-bf82-f5f2c2ed8edb"}
```

---
