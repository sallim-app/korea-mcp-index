# com.oneulsanji/catalog

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://oneulsanji.com/mcp`.


---

# 1회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_products | `{}` | 판매중 상품 2건 반환(total 2, 추천순 목록), rc=0 |
| 2 | list_events | `{}` | 진행 중 기획전·행사 0건, rc=0 |

### 답변

이 서버로는 "많이 팔리는" 상품을 알 수 없습니다. 판매량 순위나 인기순 정렬 도구가 없고, 목록 응답도 판매량이 아니라 추천순입니다.

지금 판매 중인 상품은 2개입니다.
- 햇살과농부 국내산 우리 콩 청국장 350g x 3팩: 22,000원, 무료배송, 충남 천안
- 향과씨 천안 고설재배 설향딸기(500g·1kg·2kg·3kg·4kg 중 선택): 25,000원, 무료배송, 충남 천안

진행 중인 기획전·행사도 없습니다. 따라서 어느 쪽이 더 많이 팔렸는지는 이 서버의 데이터로 답할 수 없습니다.

기준 시각: 2026-12-01 05:05 (UTC 표기, 서버 dataAsOf)

출처: 오늘산지 (https://oneulsanji.com)

### 근거로 쓴 응답 발췌

```
{"query":null,"total":2,"offset":0,"limit":10,"nextOffset":null,"products":[{"name":"[햇살과농부] 사용 원재료 100% 국내산 살맛나는 우리 콩 청국장 350g x 3팩","slug":"cheonggukjang-domestic-soybean-350g-x3","url":"https://oneulsanji.com/products/cheonggukjang-domestic-soybean-350g-x3","price":22000,"priceText":"22,000원","composition":"350g x 3팩 · 총 1.05kg","freeShipping":true,"availability":"in_stock","availabilityText":"판매중","producer":"햇살과농부","region":"충남 천안","category":"집밥·가공식품","summary":"국내산 대두·천일염·표고버섯가루·고춧가루만 사용한, 구수한 맛과 넉넉한 1.05kg 구성의 우리콩 청국장","priceAsOf":"2026-12-01T05:05:25.848Z"},{"name":"[향과씨] 천안 고설재배 설향딸기 500g·1kg·2kg·3kg·4kg 무료배송","slug":"hyanggwassi-seolhyang-strawberry","url":"https://oneulsanji.com/products/hyanggwassi-seolhyang-strawberry","price":25000,"priceText":"25,000원","composition":"용량 5가지 중 선택","freeShipping":true,"availability":"in_stock","availabilityText":"판매중","producer":"향과씨","region":"충남 천안","category":"농산물","summary":"충남 천안 스마트팜에서 청년농부가 고설 재배해, 수확 당일 4중 포장으로 보내는 설향딸기","priceAsOf":"2026-12-01T05:05:25.848Z"}],"dataAsOf":"2026-12-01T05:05:25.848Z","source":{"name":"오늘산지","url":"https://oneulsanji.com"}}
{"events":[],"dataAsOf":"2026-12-01T05:05:33.504Z","source":{"name":"오늘산지","url":"https://oneulsanji.com"}}
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_store_info | `{}` | 스토어 소개·배송·교환·반품 정책 확인(예약 관련 내용 없음, 주문·배송 방식만 있음), rc=0 |
| 2 | search_products | `{"query":"예약"}` | 조건에 맞는 판매 중 상품 0건, rc=0 |

### 답변

이 서버에는 예약 기능이 없습니다. 예약 도구나 예약 가능한 상품이 확인되지 않았고, 예약 키워드 검색도 0건이었습니다.

이 스토어에서 할 수 있는 것은 **주문(구매)** 입니다.
- 판매 방식: 산지 공급사가 생산·포장·출고하고, 이 스토어가 선별·판매·주문 응대를 맡는 판매중개형입니다.
- 배송: 공급사에서 택배로 직접 발송하며, 배송비와 제주·도서산간 추가 운임은 상품마다 다릅니다.
- 비회원 주문 가능. 주문 취소는 공급사에 전달되기 전에만 직접 가능합니다.
- 현재 판매 중 상품은 청국장(22,000원)과 설향딸기(25,000원, 1kg 단위 등 5가지 용량 선택)입니다.

딸기 안내문의 "주문 순서대로 배송"은 예약 접수가 아니라 일반 주문 배송입니다.

기준 시각: 2026-12-01 05:05 (UTC 표기, 서버 dataAsOf)

출처: 오늘산지 (https://oneulsanji.com)

### 근거로 쓴 응답 발췌

```
{"name":"오늘산지","url":"https://oneulsanji.com","description":"가격과 품질을 보고 골라 소개하는 산지 셀렉트 마켓. 전국 산지와 지역 생산자의 먹거리를 MD가 직접 선별합니다.","model":"산지 공급사가 생산·포장·출고하고, 이 스토어가 선별·판매·주문 응대를 맡는 판매중개형 스토어입니다.","shipping":["공급사(산지)에서 직접 택배로 발송합니다.","배송비와 제주·도서산간 추가 운임은 상품마다 다르며, 상품 상세의 '배송 · 교환 · 반품'에 상품별로 안내합니다."],
{"question":"비회원도 주문할 수 있나요?","answer":"네. 비회원 주문 후에는 주문번호와 주문자 이메일로 주문을 조회할 수 있습니다."},
{"question":"주문을 취소하고 싶어요.","answer":"공급사에 주문이 전달되기 전(결제 대기·결제 완료 상태)에는 주문 상세 화면에서 직접 취소할 수 있습니다. 이후에는 고객센터로 문의해 주세요."},
{"query":"예약","total":0,"offset":0,"limit":10,"nextOffset":null,"products":[],"note":"조건에 맞는 판매 중 상품이 없습니다. 검색어를 줄이거나 list_categories 로 카테고리를 확인해 보세요.","dataAsOf":"2026-12-01T05:05:35.834Z","source":{"name":"오늘산지","url":"https://oneulsanji.com"}}
```

---

---

# 2회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_products | `{}` | 판매중 상품 2건 반환(추천순 목록, 판매량 정보 없음), rc=0 |
| 2 | list_events | `{}` | 진행 중 기획전 0건, rc=0 |

### 답변

이 서버로는 "많이 팔리는 상품"을 확인할 수 없습니다. 서버가 주는 목록은 판매량 순이 아니라 **추천순**이고, 판매량·인기 순위 정보도 없습니다.

지금 추천순 목록에 나온 판매중 상품은 두 개입니다.

- 햇살과농부 국내산 청국장 350g x 3팩: 22,000원, 무료배송
- 향과씨 천안 고설재배 설향딸기(500g~4kg 용량 선택): 25,000원, 무료배송

진행 중인 기획전도 없습니다. 실제로 많이 팔리는 상품은 이 서버 데이터로는 알 수 없어서 답하지 않겠습니다.

### 근거로 쓴 응답 발췌

```
{"query":null,"total":2,"offset":0,"limit":10,"nextOffset":null,"products":[{"name":"[햇살과농부] 사용 원재료 100% 국내산 살맛나는 우리 콩 청국장 350g x3팩","slug":"cheonggukjang-domestic-soybean-350g-x3","url":"https://oneulsanji.com/products/cheonggukjang-domestic-soybean-350g-x3","price":22000,"priceText":"22,000원","composition":"350g x 3팩 · 총 1.05kg","freeShipping":true,"availability":"in_stock","availabilityText":"판매중","producer":"햇살과농부","region":"충남 천안","category":"집밥·가공식품","summary":"국내산 대두·천일염·표고버섯가루·고춧가루만 사용한, 구수한 맛과 넉넉한 1.05kg 구성의 우리콩 청국장","priceAsOf":"2026-12-01T05:10:09.592Z"},{"name":"[향과씨] 천안 고설재배 설향딸기 500g·1kg·2kg·3kg·4kg 무료배송","slug":"hyanggwassi-seolhyang-strawberry","url":"https://oneulsanji.com/products/hyanggwassi-seolhyang-strawberry","price":25000,"priceText":"25,000원","composition":"용량 5가지 중 선택","freeShipping":true,"availability":"in_stock","availabilityText":"판매중","producer":"향과씨","region":"충남 천안","category":"농산물","summary":"충남 천안 스마트팜에서 청년농부가 고설 재배해, 수확 당일 4중 포장으로 보내는 설향딸기","priceAsOf":"2026-12-01T05:10:09.592Z"}],"dataAsOf":"2026-12-01T05:10:09.592Z","source":{"name":"오늘산지","url":"https://oneulsanji.com"}}
{"events":[],"dataAsOf":"2026-12-01T05:10:17.024Z","source":{"name":"오늘산지","url":"https://oneulsanji.com"}}
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_store_info | `{}` | 스토어 소개·배송·교환 정책 반환(예약 기능 설명 없음, 판매중개형 주문 스토어), rc=0 |
| 2 | search_products | `{"query":"예약"}` | 검색 결과 0건, rc=0 |

### 답변

이 서비스에 예약 기능은 없습니다. 이 스토어는 산지 상품을 **주문해서 사는** 판매중개형 스토어이고, 서버 응답에도 예약 상품이나 예약 절차는 없습니다. "예약"으로 상품을 검색하면 0건입니다. 진행 중인 기획전도 0건입니다.

대신 주문할 수 있는 것은 있습니다. 판매중인 상품은 청국장 350g x 3팩(22,000원)과 설향딸기(25,000원부터)입니다. 비회원도 주문할 수 있고, 주문 후 주문번호와 이메일로 조회할 수 있습니다. 공급사에 주문이 넘어가기 전에는 직접 취소할 수 있고, 그 이후에는 고객센터로 문의해야 합니다.

예약 가능 여부 자체는 이 서버 데이터로 확인할 수 없습니다. 서버가 예약 정보를 주지 않기 때문입니다.

### 근거로 쓴 응답 발췌

```
{"query":"예약","total":0,"offset":0,"limit":10,"nextOffset":null,"products":[],"note":"조건에 맞는 판매 중 상품이 없습니다. 검색어를 줄이거나 list_categories 로 카테고리를 확인해 보세요.","dataAsOf":"2026-12-01T05:10:23.382Z","source":{"name":"오늘산지","url":"https://oneulsanji.com"}}
{"name":"오늘산지","url":"https://oneulsanji.com","description":"가격과 품질을 보고 골라 소개하는 산지 셀렉트 마켓. 전국 산지와 지역 생산자의 먹거리를 MD가 직접 선별합니다.","model":"산지 공급사가 생산·포장·출고하고, 이 스토어가 선별·판매·주문 응대를 맡는 판매중개형 스토어입니다.","shipping":["공급사(산지)에서 직접 택배로 발송합니다.","배송비와 제주·도서산간 추가 운임은 상품마다 다르며, 상품 상세의 '배송 · 교환 · 반품'에 상품별로 안내합니다."],"returns":{"summary":"상품 하자·오배송은 무료 교환·반품 (접수 기간은 상품별 안내)","details":["상품 하자·파손·오배송은 수령 즉시 사진과 함께 고객센터로 알려 주세요. 왕복 배송비는 판매자가 부담합니다.","식품 특성상 단순 변심에 의한 반품은 개봉·훼손 등으로 상품 가치가 현저히 감소한 경우 제한될 수 있습니다.","냉장·발효식품은 수령 즉시 상태를 확인해 주시고, 문제가 있으면 사진과 함께 알려주세요."],"returnDays":7},"customerService":{"email":"contact@bluebutton.kr","phone":"070-8095-1619","hours":"평일 10:00 – 17:00 (점심 12:00 – 13:00, 주말·공휴일 휴무)"},"business":{"companyName":"블루버튼","representative":"전병훈","registrationNo":"480-25-02207","privacyOfficer":"블루버튼 개인정보보호팀 (privacy@bluebutton.kr)"},"faqs":[{"question":"주문을 취소하고 싶어요.","answer":"공급사에 주문이 전달되기 전(결제 대기·결제 완료 상태)에는 주문 상세 화면에서 직접 취소할 수 있습니다. 이후에는 고객센터로 문의해 주세요."},{"question":"비회원도 주문할 수 있나요?","answer":"네. 비회원 주문 후에는 주문번호와 주문자 이메일로 주문을 조회할 수 있습니다."}]
```

---

---

# 3회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_products | `{}` | 상품 2건(total=2), 판매중 표시, rc=0 |
| 2 | list_events | `{}` | 진행 중 행사 0건, rc=0 |

### 답변

이 서버로는 "많이 팔리는" 순위를 확인할 수 없습니다. 판매량이나 인기순 데이터가 응답에 없습니다.
상품 목록 기본 정렬은 추천순이고, 지금 판매 중인 상품은 2개입니다.

- [햇살과농부] 국내산 우리 콩 청국장 350g x 3팩: 22,000원, 무료배송, 충남 천안
- [향과씨] 천안 고설재배 설향딸기(500g~4kg, 용량 5종 중 선택): 25,000원, 무료배송, 충남 천안

진행 중인 기획전·행사도 없습니다. 따라서 "많이 팔리는 상품"이라고 단정할 근거가 없고, 위 2개가 판매 중인 전부입니다.

### 근거로 쓴 응답 발췌

```
{"query":null,"total":2,"offset":0,"limit":10,"nextOffset":null,"products":[{"name":"[햇살과농부] 사용 원재료 100% 국내산 살맛나는 우리 콩 청국장 350g x 3팩","slug":"cheonggukjang-domestic-soybean-350g-x3","url":"https://oneulsanji.com/products/cheonggukjang-domestic-soybean-350g-x3","price":22000,"priceText":"22,000원","composition":"350g x 3팩 · 총 1.05kg","freeShipping":true,"availability":"in_stock","availabilityText":"판매중","producer":"햇살과농부","region":"충남 천안","category":"집밥·가공식품","summary":"국내산 대두·천일염·표고버섯가루·고춧가루만 사용한, 구수한 맛과 넉넉한 1.05kg 구성의 우리콩 청국장","priceAsOf":"2026-12-01T05:12:48.644Z"},{"name":"[향과씨] 천안 고설재배 설향딸기 500g·1kg·2kg·3kg·4kg 무료배송","slug":"hyanggwassi-seolhyang-strawberry","url":"https://oneulsanji.com/products/hyanggwassi-seolhyang-strawberry","price":25000,"priceText":"25,000원","composition":"용량 5가지 중 선택","freeShipping":true,"availability":"in_stock","availabilityText":"판매중","producer":"향과씨","region":"충남 천안","category":"농산물","summary":"충남 천안 스마트팜에서 청년농부가 고설 재배해, 수확 당일 4중 포장으로 보내는 설향딸기","priceAsOf":"2026-12-01T05:12:48.644Z"}],"dataAsOf":"2026-12-01T05:12:48.644Z","source":{"name":"오늘산지","url":"https://oneulsanji.com"}}
{"events":[],"dataAsOf":"2026-12-01T05:12:51.023Z","source":{"name":"오늘산지","url":"https://oneulsanji.com"}}
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_store_info | `{}` | 스토어 소개·정책 응답, 예약 관련 항목 없음(판매중개형 주문 스토어로 설명), rc=0 |

### 답변

이 서버에는 예약 기능이 없습니다. 예약 도구도, 예약 가능한 상품·서비스 정보도 응답에 없습니다.
스토어 소개에 따르면 이곳은 산지 공급사의 먹거리를 골라 파는 "판매중개형 스토어"로, 예약이 아니라 **주문·구매**를 받습니다.

- 주문 가능한 상품은 현재 2개(청국장, 설향딸기)뿐입니다.
- 설향딸기는 FAQ에 "지금 주문 순서대로 배송하고 있습니다"라고 되어 있어 예약이 아닌 즉시 주문 구조입니다.
- 비회원도 주문할 수 있고, 주문 취소는 공급사에 주문이 전달되기 전에만 직접 가능합니다.

이 서버로 확인되지 않는 예약 가능 여부는 고객센터(070-8095-1619, 평일 10:00–17:00, 주말·공휴일 휴무)에 직접 문의해 주세요.

### 근거로 쓴 응답 발췌

```
"model":"산지 공급사가 생산·포장·출고하고, 이 스토어가 선별·판매·주문 응대를 맡는 판매중개형 스토어입니다."
"description":"가격과 품질을 보고 골라 소개하는 산지 셀렉트 마켓. 전국 산지와 지역 생산자의 먹거리를 MD가 직접 선별합니다."
"question":"주문을 취소하고 싶어요.","answer":"공급사에 주문이 전달되기 전(결제 대기·결제 완료 상태)에는 주문 상세 화면에서 직접 취소할 수 있습니다. 이후에는 고객센터로 문의해 주세요."
"question":"비회원도 주문할 수 있나요?","answer":"네. 비회원 주문 후에는 주문번호와 주문자 이메일로 주문을 조회할 수 있습니다."
"question":"향과씨 설향딸기는 언제 받을 수 있나요?","answer":"올겨울 향과씨 설향딸기는 수확을 시작해 지금 주문 순서대로 배송하고 있습니다. 매일 수확해 그날 4중 포장으로 보내며, 제주·도서산간을 포함해 전 지역 무료배송입니다."
"customerService":{"email":"contact@bluebutton.kr","phone":"070-8095-1619","hours":"평일 10:00 – 17:00 (점심 12:00 – 13:00, 주말·공휴일 휴무)"}
```

---
