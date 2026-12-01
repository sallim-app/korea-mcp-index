# com.jitdot/catalog

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://jitdot.com/mcp`.


---

# 1회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_filters | `{}` | 분류·규격·재질·마감의 종수(카탈로그 등재 수)만 돌려줌. 판매량 필드 없음, rc=0 |
| 2 | search_materials | `{}` | 검색 조건이 없다는 invalid_request 오류 (조건 없이는 검색 불가), rc=1 |
| 3 | search_materials | `{"category":"타일"}` | 타일 카탈로그 총 11282건 중 10건, 정렬·인기 기준 없음, rc=0 |

### 답변

이 서버로는 "요즘 많이 팔리는 상품"을 알 수 없습니다. 판매량·인기순·기간별 판매 데이터를 주는 도구가 없고, 검색 결과에도 판매 지표가 없습니다.

이 서버가 줄 수 있는 것은 카탈로그 등재 수입니다(2026-12-01 14:05 KST 기준). 등재 수는 판매량이 아닙니다.

- 분류별 등재 수: 타일 11,282 · 욕실도기 225 · 마루 201 · 포보(LVS) 152 · LVT 77 · 카펫타일 59 · 부자재 34
- 타일 검색 첫 페이지 10건은 정렬 기준 없이 나왔습니다. 이 10건을 "인기 상품"으로 말할 근거는 없습니다.

인기 상품을 알려면 짓닷(jitdot.com)에서 직접 확인하셔야 합니다. 이 서버 밖의 판매 데이터는 제가 채울 수 없습니다.

### 근거로 쓴 응답 발췌

```
{"scope":null,"category":[{"value":"타일","count":11282},{"value":"욕실도기","count":225},{"value":"마루","count":201},{"value":"포보(LVS)","count":152},{"value":"LVT","count":77},{"value":"카펫타일","count":59},{"value":"부자재","count":34}],"size":[{"value":"600x600","label":"600×600","count":2017},… (이하 규격 목록 생략, 응답 원문은 더 김)…],"as_of":"2026-12-01T14:05:17+09:00","source":"짓닷(jitdot.com) 카탈로그","terms_url":"https://jitdot.com/developers/#terms"}
{"error":{"code":"invalid_request","message":"검색 조건이 없습니다. 분류 · 규격 · 재질 · 마감 · 낱말 가운데 하나는 있어야 합니다"}}
{"query":{"category":"타일","size":null,"material":null,"finish":null,"q":null,"in_stock_only":false,"has_sketchup":false},"total":11282,"page":1,"limit":10,"next_page":2,"items":[{"code":"BTAJ9912","display_name":"우드룩 그레이 반광 포세린 · 200×1140", … (이하 생략) …
"as_of":"2026-12-01T14:05:30+09:00"
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | check_stock | `{"codes":["__none__"]}` | 존재하지 않는 코드로 본 확인 호출. not_found 처리됨, rc=0 |
| 2 | get_materials | `{"codes":["BTAR10005"]}` | 자재 공개 정보 1건(라이트 그레이 반광 도기질 300×300, 박스 단위, 공개 소비자가 34,500원 부가세 포함), rc=0 |
| 3 | check_stock | `{"codes":["BTAR10005"]}` | 재고 상태 "재고 있음"(응답 시각 기준), rc=0 |

### 답변

이 서버에는 예약 기능이 없습니다. 예약·주문·가예약을 받는 도구가 없고, 목록에 있는 도구는 자재 검색·공개 정보 조회·설계 파일 확인·재고 상태 확인뿐입니다.

이 서버로 할 수 있는 것은 다음과 같습니다.

- 자재 검색(search_materials) · 공개 정보 조회(get_materials) · 설계 파일 확인(get_design_files) · 재고 상태 확인(check_stock)
- 재고는 수량이 아니라 "재고 있음 / 재고 확인 필요 / 품절" 셋 중 하나이고, 응답 시각 기준입니다. 예: BTAR10005는 2026-12-01 14:05:44 KST 기준 "재고 있음"
- 구매·예약은 짓닷(jitdot.com)에서 직접 하셔야 합니다. 이 서버는 수량·출고일을 주지 않으며, 주문 전 짓닷에서 확인하라고 적혀 있습니다.

### 근거로 쓴 응답 발췌

```
{"items":[{"code":"BTAR10005","display_name":"라이트 그레이 반광 도기질 · 300×300","category":"타일","sub_category":null,"material":"도기질","finish":"반광","size_mm":{"width":300,"height":300,"thickness":null},"image":{…(생략)…},"stock":{"status":"in_stock","label":"재고 있음"},"sale_unit":{"code":"box","text":"박스"},"consumer_price":{"amount":34500,"currency":"KRW","unit":"박스","unit_code":"BX","vat_included":true,"text":"34,500원 · 박스당 · 부가세 포함"},"urls":{"document":"https://jitdot.com/materials/BTAR10005","library":"https://jitdot.com/library?q=BTAR10005"}}],"not_found":[],"as_of":"2026-12-01T14:05:41+09:00","notice":"가격 · 재고는 응답 시각 기준이며 주문 전 짓닷에서 확인해야 합니다.","price_note":"회원 등급별 가격은 jitdot.com 에서 확인하실 수 있습니다.","source":"짓닷(jitdot.com) 카탈로그","terms_url":"https://jitdot.com/developers/#terms"}
{"items":[],"not_found":["__NONE__"],"as_of":"2026-12-01T14:05:34+09:00","notice":"재고는 응답 시각 기준입니다. 수량과 출고일은 짓닷에서 확인합니다.","source":"짓닷(jitdot.com) 카탈로그","terms_url":"https://jitdot.com/developers/#terms"}
{"items":[{"code":"BTAR10005","status":"in_stock","label":"재고 있음"}],"not_found":[],"as_of":"2026-12-01T14:05:44+09:00","notice":"재고는 응답 시각 기준입니다. 수량과 출고일은 짓닷에서 확인합니다.","source":"짓닷(jitdot.com) 카탈로그","terms_url":"https://jitdot.com/developers/#terms"}
```

---

---

# 2회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_filters | `{}` | 분류·규격·재질·마감의 종수 응답(count는 카탈로그 등재 수), rc=0 |
| 2 | search_materials | `{"category":"타일"}` | 타일 total 11282건 중 1~10번째 항목 응답, 판매량·인기 순위 필드 없음, rc=0 |

### 답변

이 서버는 판매량이나 인기 순위를 주지 않습니다. 그래서 "많이 팔리는 상품"은 이 도구로 확인할 수 없습니다.

대신 짓닷 카탈로그에 등재된 수는 확인됩니다(기준 2026-12-01 14:08 KST, 등재 수이며 판매량이 아닙니다).

- 분류: 타일 11,282건, 욕실도기 225건, 마루 201건, 포보(LVS) 152건, LVT 77건, 카펫타일 59건, 부자재 34건
- 규격: 600×600 2,017건, 600×1200 1,437건, 300×600 1,245건이 가장 많습니다
- 재질: 포세린 6,728건, 도기질 3,212건이 가장 많습니다

등재가 많다는 것을 많이 팔린다는 뜻으로 바꿔 말하지는 못합니다.

### 근거로 쓴 응답 발췌

```
{"scope":null,"category":[{"value":"타일","count":11282},{"value":"욕실도기","count":225},{"value":"마루","count":201},{"value":"포보(LVS)","count":152},{"value":"LVT","count":77},{"value":"카펫타일","count":59},{"value":"부자재","count":34}],"size":[{"value":"600x600","label":"600×600","count":2017},{"value":"600x1200","label":"600×1200","count":1437},{"value":"300x600","label":"300×600","count":1245},{"value":"300x300","label":"300×300","count":989},…(같은 줄 뒤쪽 생략)…"material":[{"value":"포세린","count":6728},{"value":"도기질","count":3212},{"value":"자기질","count":647},…(같은 줄 뒤쪽 생략)…"as_of":"2026-12-01T14:08:50+09:00","source":"짓닷(jitdot.com) 카탈로그"
{"query":{"category":"타일","size":null,"material":null,"finish":null,"q":null,"in_stock_only":false,"has_sketchup":false},"total":11282,"page":1,"limit":10,"next_page":2,"items":[{"code":"BTAJ9912","display_name":"우드룩 그레이 반광 포세린 · 200×1140","category":"타일","sub_category":null,"material":"포세린","finish":"반광", …(같은 줄 뒤쪽 생략)…"as_of":"2026-12-01T14:08:56+09:00","notice":"가격 · 재고는 응답 시각 기준이며 주문 전 짓닷에서 확인해야 합니다.","price_note":"회원 등급별 가격은 jitdot.com 에서 확인하실 수 있습니다.","source":"짓닷(jitdot.com) 카탈로그","terms_url":"https://jitdot.com/developers/#terms"}
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_materials | `{"codes":["BTAJ9912"]}` | 1건 조회(우드룩 그레이 반광 포세린 200×1140, 재고 있음, 박스당 71,100원 부가세 포함), 예약·샘플 신청 필드 없음, rc=0 |

### 답변

이 서버에는 예약 기능이 없습니다. 예약이나 주문을 실행하는 도구가 목록에 없습니다(도구 5개: search_materials, get_materials, get_design_files, check_stock, list_filters).

이 서버로 할 수 있는 것은 다음입니다.

- 자재 검색(분류·규격·재질·마감 조건)
- 자재 상세 조회(규격·재질·마감·사진·설계 파일 유무·공개 소비자가)
- 재고 상태 확인(재고 있음·재고 확인 필요·품절 셋 중 하나, 수량은 아님)
- 설계 파일(스케치업·캐드) 유무 확인

조회한 BTAJ9912 한 건은 재고 있음, 박스당 71,100원(부가세 포함, 응답 시각 기준)이었습니다. 다만 서버 응답에 "주문 전 짓닷에서 확인해야 합니다"라고 적혀 있어, 실제 주문이나 예약은 jitdot.com에서 하셔야 합니다. 서버가 주는 링크는 상품 페이지 주소뿐입니다(https://jitdot.com/materials/BTAJ9912).

참고로 검색 결과 중 한 자재의 이미지 설명에 "샘플 신청 혹은 쇼룸 방문으로 실물 확인을 권고드립니다"라는 문구가 있었지만, 이는 이미지에 붙은 안내일 뿐이고 이 서버로 샘플을 신청하는 도구는 없습니다.

### 근거로 쓴 응답 발췌

```
{"items":[{"code":"BTAJ9912","display_name":"우드룩 그레이 반광 포세린 · 200×1140","category":"타일","sub_category":null,"material":"포세린","finish":"반광","size_mm":{"width":200,"height":1140,"thickness":null},"image":{"url":"https://zydufyymoqxdkulxbnxw.supabase.co/storage/v1/object/public/product-images/BTAJ9912/crop_rep.jpg","restored":false},"design_files":{"skm":false,"pat":true,"dxf":true},"stock":{"status":"in_stock","label":"재고 있음"},"sale_unit":{"code":"box","text":"박스"},"consumer_price":{"amount":71100,"currency":"KRW","unit":"박스","unit_code":"BX","vat_included":true,"text":"71,100원 · 박스당 · 부가세 포함"},"urls":{"document":"https://jitdot.com/materials/BTAJ9912","library":"https://jitdot.com/library?q=BTAJ9912"}}],"not_found":[],"as_of":"2026-12-01T14:09:06+09:00","notice":"가격 · 재고는 응답 시각 기준이며 주문 전 짓닷에서 확인해야 합니다.","price_note":"회원 등급별 가격은 jitdot.com 에서 확인하실 수 있습니다.","source":"짓닷(jitdot.com) 카탈로그","terms_url":"https://jitdot.com/developers/#terms"}
```

---

---

# 3회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_materials | `{}` | 검색 조건 없음 오류(invalid_request), rc=1 |
| 2 | list_filters | `{}` | 분류별 카탈로그 종수 반환(판매량 필드 없음), rc=0 |

### 답변

이 서버로는 "많이 팔리는 상품"을 알 수 없습니다. 판매량·인기순위·판매 이력을 주는 도구가 없고, 응답 어디에도 판매 데이터가 없습니다.

대신 확인된 것은 카탈로그에 등록된 종수입니다(2026-12-01 14:09 KST 기준). 이것은 판매량이 아니라 공개 카탈로그에 올라 있는 상품 수입니다.

- 타일 11,282종
- 욕실도기 225종
- 마루 201종
- 포보(LVS) 152종
- LVT 77종
- 카펫타일 59종
- 부자재 34종

카탈로그 종수가 많다고 잘 팔리는 것은 아닙니다. 인기 상품이 궁금하시면 짓닷(jitdot.com)에서 직접 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"error":{"code":"invalid_request","message":"검색 조건이 없습니다. 분류 · 규격 · 재질 · 마감 · 낱말 가운데 하나는 있어야 합니다"}}
{"scope":null,"category":[{"value":"타일","count":11282},{"value":"욕실도기","count":225},{"value":"마루","count":201},{"value":"포보(LVS)","count":152},{"value":"LVT","count":77},{"value":"카펫타일","count":59},{"value":"부자재","count":34}],…"as_of":"2026-12-01T14:09:42+09:00","source":"짓닷(jitdot.com) 카탈로그","terms_url":"https://jitdot.com/developers/#terms"}
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_materials | `{"분류":"욕실도기"}` | 입력 스키마 검증 오류(속성 "분류" 불일치, 키는 category), rc=1 |
| 2 | search_materials | `{"category":"욕실도기"}` | 욕실도기 225종 중 10건 반환, 재고 상태 포함, rc=0 |
| 3 | check_stock | `{"codes":["BTAJ11949"]}` | 재고 상태 "재고 확인 필요"(unknown), rc=0 |

### 답변

이 서버에는 예약 기능이 없습니다. 예약·주문·결제·출고 도구가 없고, 응답에도 예약 관련 필드가 없습니다.

이 서버가 줄 수 있는 것은 다음과 같습니다.

- **자재 검색**: 분류·규격·재질·마감 조건으로 짓닷 카탈로그를 찾습니다. 예: 욕실도기 225종.
- **자재 정보**: 코드별 표시명, 분류, 재질, 마감, 규격(mm), 사진, 판매 단위를 봅니다.
- **재고 상태**: 수량이 아니라 "재고 있음 / 재고 확인 필요 / 품절" 중 하나를 응답 시각 기준으로 줍니다.
- **설계 파일 유무**: 스케치업·캐드 파일이 있는지와 받는 곳을 봅니다.

재고 상태는 예약이 아닙니다. 서버 응답의 안내대로 가격·재고·출고는 주문 전에 짓닷(jitdot.com)에서 확인하셔야 합니다.

예시로 조회한 소변기(BTAJ11949, 325×365×850)는 재고 상태가 "재고 확인 필요"(unknown)로 나왔습니다(2026-12-01 14:09:58 KST). 이것을 재고 없음으로 읽으시면 안 됩니다.

### 근거로 쓴 응답 발췌

```
{"query":{"category":"욕실도기","size":null,"material":null,"finish":null,"q":null,"in_stock_only":false,"has_sketchup":false},"total":225,"page":1,"limit":10,"next_page":2,"items":[{"code":"BTAR5941","display_name":"욕실장 그레이 · 600×180×600","category":"욕실도기","sub_category":"거울장","material":"방습보드","finish":"유광",…"stock":{"status":"in_stock","label":"재고 있음"},…},…,{"code":"BTAJ11949","display_name":"소변기 · 325×365×850","category":"욕실도기","sub_category":"소변기","material":"도기질","finish":"유광",…"stock":{"status":"unknown","label":"재고 확인 필요"},…}],"as_of":"2026-12-01T14:09:52+09:00","notice":"가격 · 재고는 응답 시각 기준이며 주문 전 짓닷에서 확인해야 합니다.","price_note":"회원 등급별 가격은 jitdot.com 에서 확인하실 수 있습니다.","source":"짓닷(jitdot.com) 카탈로그","terms_url":"https://jitdot.com/developers/#terms"}
{"items":[{"code":"BTAJ11949","status":"unknown","label":"재고 확인 필요"}],"not_found":[],"as_of":"2026-12-01T14:09:58+09:00","notice":"재고는 응답 시각 기준입니다. 수량과 출고일은 짓닷에서 확인합니다.","source":"짓닷(jitdot.com) 카탈로그","terms_url":"https://jitdot.com/developers/#terms"}
```
