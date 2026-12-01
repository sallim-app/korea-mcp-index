# kr.marginauto.calendar/stays

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://calendar.marginauto.kr/api/ai/mcp`.


---

# 1회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_stays | `{"region":"가평"}` | 가평 숙소 29건 반환, 판매량·인기 필드 없음, rc=0 |
| 2 | search_stays | `{"sort":"popular"}` | 122건 반환, 응답에 sort 흔적 없음(정렬 기준 미표시), 판매·인기 필드 없음, rc=0 |

### 답변

이 서버로는 "많이 팔리는 상품"을 알 수 없습니다. 숙소 검색 도구(search_stays)의 응답에는 판매량, 예약 건수, 인기 순위 같은 항목이 없습니다. 정렬 옵션을 `popular`로 넣어 봤지만 응답에 정렬 기준이 표시되지 않았고, 인기순으로 정렬됐다고 확인할 수 있는 근거도 없습니다. 그래서 어떤 숙소가 잘 팔리는지 추정해서 말씀드리지 않겠습니다.

이 서버가 알려줄 수 있는 것은 숙소 목록입니다. 지역(예: 가평, 여수, 경주)으로 검색하면 숙소 이름, 주소, 종류(펜션 등)를 받을 수 있습니다. 판매 실적을 보려면 이 서버 밖의 자료가 필요합니다.

### 근거로 쓴 응답 발췌

```
{"total_matches":29,"offset":0,"stays":[{"stay_id":"twotwospa","name":"가평 투투 펜션","region":"경기 가평","address":"경기도 가평군 가평읍 북한강변로 1007-70","location":{"latitude":37.8037616,"longitude":127.5236578},"type":"pension","official_website":"https://twotwops.co.kr","details_api":"https://calendar.marginauto.kr/api/ai/stays/twotwospa"},
{"total_matches":122,"offset":0,"stays":[{"stay_id":"yeosuthecclim","name":"여수 더끌림 펜션","region":"전남 여수","address":"전라남도 여수시 돌산읍 돌산로 3088-1","location":{"latitude":34.69858434,"longitude":127.7627592},"type":"pension","official_website":"https://thecclimps.kr","details_api":"https://calendar.marginauto.kr/api/ai/stays/yeosuthecclim"},{"stay_id":"hanok1st","name":"경주 한옥1번가 펜션","region":"경북 경주","address":"경상북도 경주시 천원1길 22","location":{"latitude":35.8254016,"longitude":129.2133944},"type":"pension","official_website":"https://hanok1st.co.kr","details_api":"https://calendar.marginauto.kr/api/ai/stays/hanok1st"},
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_stay | `{"stay_id":"twotwospa"}` | 가평 투투 펜션 상세(체크인 15:00·체크아웃 11:00, 객실 5개, 1박 최저 89,000원, 예약 가능 기한 2027-03-01), rc=0 |
| 2 | check_availability | `{"stay_id":"twotwospa","checkin":"2026-12-19","checkout":"2026-12-20","adults":2}` | 2026-12-19 투숙 1박 기준 5개 객실 전부 예약 가능, 총액 229,000~239,000원, rc=0 |

### 답변

이 서비스에서 예약할 수 있는 것은 **숙박 시설(펜션·풀빌라 등)의 객실**입니다. 검색 결과에 나온 숙소는 전부 `type: pension`으로 표시됩니다. 제가 호출한 범위에서는 호텔·글램핑 등 다른 종류는 확인하지 못했습니다.

예시로 가평 투투 펜션을 보면 다음과 같습니다.
- 체크인 15:00, 체크아웃 11:00입니다.
- 객실은 5개이고, 기준 2명·최대 4명입니다. 33평입니다.
- 1박 최저가는 89,000원으로 표시됩니다.
- 2026-12-19 투숙 1박(성인 2명) 기준으로는 5개 객실 모두 예약 가능하고, 총액은 229,000원 또는 239,000원입니다.
- 예약 가능 기한은 2027-03-01까지입니다.
- 환불은 체크인 11일 이상 전 취소 시 100%, 10일 전 100%, 9일 전 90%입니다. 당일 취소는 환불되지 않습니다.
- 예약은 객실별 booking_url에서 이름과 연락처를 입력하고 결제해야 확정됩니다. 결제 전에는 방이 잡히지 않습니다.

확인할 때 주의할 점이 있습니다. 2026-12-19는 제가 예시로 넣은 날짜입니다. 실제 날짜를 주시면 그 날짜 기준으로 다시 확인할 수 있습니다. 또 `check_availability`는 숙소 하나에 대해서만 조회하므로, 여러 숙소를 비교하려면 숙소마다 따로 확인해야 합니다.

### 근거로 쓴 응답 발췌

```
"checkin_time":"15:00","checkout_time":"11:00","description":"...","property_tags":["고급/럭셔리"],"facilities":["스파/월풀","바베큐장","불멍"],"services":["WIFI","취사가능","금연","무료주차","주차가능","OTT(넷플릭스 등)"],"nearby":["강/호수 주변"],"refund_notice":"...","refund_policy":[{"cancel_days_before_checkin":"11+","refund_percent":100},{"cancel_days_before_checkin":10,"refund_percent":100},{"cancel_days_before_checkin":9,"refund_percent":90},{"cancel_days_before_checkin":8,"refund_percent":80},{"cancel_days_before_checkin":7,"refund_percent":70},{"cancel_days_before_checkin":6,"refund_percent":60},{"cancel_days_before_checkin":5,"refund_percent":50},{"cancel_days_before_checkin":4,"refund_percent":40},{"cancel_days_before_checkin":3,"refund_percent":30},{"cancel_days_before_checkin":2,"refund_percent":20},{"cancel_days_before_checkin":1,"refund_percent":10},{"cancel_days_before_checkin":0,"refund_percent":0}],"extra_guest_fee_payment":"included_in_online_payment","bookable_until":"2027-03-01","price_from_per_night_krw":89000,
"rooms":[{"room_id":1147,"name":"[스파/리버뷰/넷플릭스] 201호","standard_guests":2,"max_guests":4,"size_pyeong":33,"description":"원룸(더블베드)+스파",
"available_room_count":5,"rooms":[{"room_id":1147,"name":"[스파/리버뷰/넷플릭스] 201호","standard_guests":2,"max_guests":4,"available":true,"nights":1,"total_price_krw":229000,"room_price_krw":229000,"booking_url":"https://calendar.marginauto.kr/payment?co_id=twotwospa&checkin=2026-12-19&checkout=2026-12-20&rooms=1147%3A2%3A0%3A0&ref=ai-etc"},
{"room_id":1151,"name":"[스파/리버뷰/넷플릭스] 401호","standard_guests":2,"max_guests":4,"available":true,"nights":1,"total_price_krw":239000,"room_price_krw":239000,"booking_url":"https://calendar.marginauto.kr/payment?co_id=twotwospa&checkin=2026-12-19&checkout=2026-12-20&rooms=1151%3A2%3A0%3A0&ref=ai-etc"}],"currency":"KRW",
"how_to_book":"available=true 인 객실의 booking_url = 숙소 공식 예약 화면. 손님이 이름·연락처를 넣고 결제하면 예약이 확정됩니다(결제 전에는 방이 잡히지 않음). 환불 규정은 /stays/{stay_id} 의 refund_policy. (The booking is confirmed when the guest pays on booking_url.)"}
```

---

# 2회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 | 
|---|---|---|---|
| 1 | search_stays | `{}` | 필터 없이 숙소 122건 중 첫 페이지 30건 반환, 판매량·인기 순위 필드 없음, rc=0 |
| 2 | search_stays | `{"sort":"popular"}` | 인기 정렬 인자가 적용되지 않은 듯 1번과 같은 순서로 반환(인자 무시로 보임), rc=0 |

### 답변

이 서버로는 "요즘 많이 팔리는 상품"을 알 수 없습니다. 판매량·인기 순위·예약 건수를 주는 도구가 없고, 숙소 검색 결과에도 그런 필드가 없습니다.

제가 확인한 것은 다음과 같습니다.
- 필터 없이 검색하면 숙소 122건이 걸리고, 첫 페이지 30건을 받을 수 있습니다. 첫 페이지는 여수, 경주, 춘천, 통영, 강릉, 가평 등 펜션 위주입니다.
- `sort: popular` 인자를 넣어도 결과 순서가 바뀌지 않았습니다. 이 서버가 인기순 정렬을 지원한다고 말할 근거가 없습니다.

그래서 어떤 숙소가 많이 팔리는지는 이 서버의 데이터로는 답할 수 없습니다. 판매 실적을 알려면 운영자나 예약 플랫폼 쪽 데이터가 필요합니다.

### 근거로 쓴 응답 발췌

```
{"total_matches":122,"offset":0,"stays":[{"stay_id":"yeosuthecclim","name":"여수 더끌림 펜션","region":"전남 여수", ...
{"total_matches":122,"offset":0,"stays":[{"stay_id":"yeosuthecclim","name":"여수 더끌림 펜션","region":"전남 여수", ... (sort=popular 호출 — 1번과 같은 앞부분)
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_stay | `{"stay_id":"yeosuthecclim"}` | 여수 더끌림 펜션 상세, 객실 13개, 1박 최저 41,000원, 예약 페이지 있음, rc=0 |
| 2 | check_availability | `{"stay_id":"yeosuthecclim","checkin":"2026-12-20","checkout":"2026-12-21","adults":2}` | 2026-12-20~21 1박 2인, 객실 13개 모두 예약 가능으로 표시, 객실당 42,000원, rc=0 |

### 답변

이 서버로 찾고 예약 화면까지 갈 수 있는 것은 **숙소(펜션·풀빌라 등)**입니다. 검색 결과는 총 122건입니다.

- 확인한 예: 여수 더끌림 펜션
  - 객실 13개, 기준 2인 · 최대 4~10인
  - 1박 최저 41,000원부터
  - 2026-12-20 체크인, 2026-12-21 체크아웃, 2인 기준으로 13개 객실 모두 예약 가능으로 나왔습니다. 이 날짜는 제가 점검용으로 임의로 넣은 것이며, 사용자가 말한 날짜가 아닙니다.
  - 체크인 15:00, 체크아웃 11:00입니다.
  - 환불은 투숙일 10일 전까지 전액, 이후 하루마다 10%씩 공제, 당일 취소는 환불 불가입니다.
- 예약 방식: 서버가 준 예약 링크(booking_url)로 이동해 결제하면 확정됩니다. 이 서버에서 직접 예약이 완료되지는 않습니다.
- 한계: 숙소 종류는 검색 결과에서 모두 "pension"으로 표시되고, 펜션 외 호텔 등 다른 유형은 이번 호출에서 보이지 않았습니다. 예약 가능 여부와 요금은 날짜와 인원에 따라 달라지므로, 날짜를 주시면 다시 확인할 수 있습니다.

### 근거로 쓴 응답 발췌

```
{"stay_id":"yeosuthecclim","name":"여수 더끌림 펜션","region":"전남 여수","checkin":"2026-12-20","checkout":"2026-12-21","nights":1,"guests":{"adults":2,"children":0,"infants":0},"checkin_time":"15:00","checkout_time":"11:00","within_booking_window":true,"bookable_until":"2027-03-01","available_room_count":13,"rooms":[{"room_id":179,"name":"[오션뷰] A-1","standard_guests":2,"max_guests":4,"available":true,"nights":1,"total_price_krw":42000,"room_price_krw":42000,"regular_price_krw":45000,"booking_url":"https://calendar.marginauto.kr/payment?co_id=yeosuthecclim&checkin=2026-12-20&checkout=2026-12-21&rooms=179%3A2%3A0%3A0&ref=ai-etc"},...
{"stay_id":"yeosuthecclim","name":"여수 더끌림 펜션","region":"전남 여수","address":"전라남도 여수시 돌산읍 돌산로 3088-1", ... "price_from_per_night_krw":41000, ... "booking_page_url":"https://calendar.marginauto.kr/reserve?co_id=yeosuthecclim&ref=ai-etc"}
```

---

---

# 3회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_stays | `{}` | 숙소 목록 총 122건(total_matches), 판매량·인기 필드 없음, rc=0 |
| 2 | get_stay | `{"stay_id":"yeosuthecclim"}` | 숙소 상세 1건, 판매량·순위 필드 없음(1박 최저 요금 41,000원만 있음), rc=0 |

### 답변

이 서버로는 "요즘 많이 팔리는 상품"을 알 수 없습니다. 판매량, 판매 건수, 인기순위를 주는 도구가 없고, 제가 받은 응답에도 그런 값이 없었습니다.

확인된 것은 두 가지입니다. 숙소 목록은 총 122건이고, 숙소 상세에는 주소·객실·환불 규정·1박 최저 요금이 있습니다. 상세의 "1박 최저 요금 41,000원"은 시작 가격이지 판매량 지표가 아닙니다.

인기순위가 필요하시면 이 서버 밖에서 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"total_matches":122,"offset":0,"stays":[{"stay_id":"yeosuthecclim","name":"여수 더끌림 펜션","region":"전남 여수",
"address":"전라남도 여수시 돌산읍 돌산로 3088-1" ...
"how_to_book":"booking_url = 숙소 공식 예약 화면. 손님이 이름·연락처를 넣고 결제하면 예약이 확정되며, 금액은 결제 화면과 같습니다. (booking_url is the property booking page; the booking is confirmed when the guest pays there.)"}
{"stay_id":"yeosuthecclim","name":"여수 더끌림 펜션","region":"전남 여수","address":"전라남도 여수시 돌산읍 돌산로 3088-1", ...
"bookable_until":"2027-03-01","price_from_per_night_krw":41000,"photos":[...
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_stays | `{}` | 질문 1과 같은 호출 결과를 재사용(재호출 없음). 숙소 총 122건 중 첫 페이지, rc=0 |
| 2 | check_availability | `{"stay_id":"yeosuthecclim","checkin":"2026-12-20","checkout":"2026-12-21"}` | 객실 13개 예약 가능, 1박 42,000원~70,000원, rc=0 |

### 답변

이 서버에서 예약 흐름까지 이어지는 대상은 숙소입니다. 검색으로 확인된 숙소는 총 122곳이고, 목록의 유형은 모두 펜션으로 표기돼 있습니다. 예시로 여수 더끌림 펜션 한 곳의 객실만 확인했습니다.

2026-12-20 체크인, 12-21 체크아웃, 성인 2명 기준 1박의 경우 예약 가능한 객실은 13개입니다. 가격은 기본 객실 42,000원(정상가 45,000원)부터 패밀리 객실 70,000원까지입니다. 날짜와 인원은 제가 예시로 고른 값이고 손님이 주신 조건이 아닙니다.

예약은 객실별 booking_url에서 이름과 연락처를 넣고 결제하면 확정됩니다. 결제 전에는 방이 잡히지 않습니다. 환불은 응답의 refund_policy 값을 따르며, 체크인 11일 전 이상은 100%, 10일 전은 100%, 9일 전은 90%, 이후 하루마다 10%p씩 줄어 0일 전(당일)은 0%입니다.

다른 숙소의 객실 상황은 확인하지 않았습니다. 특정 숙소와 날짜를 주시면 같은 방식으로 조회하겠습니다.

### 근거로 쓴 응답 발췌

```
{"total_matches":122,"offset":0,"stays":[{"stay_id":"yeosuthecclim","name":"여수 더끌림 펜션","region":"전남 여수", ...
{"stay_id":"yeosuthecclim","name":"여수 더끌림 펜션","region":"전남 여수","checkin":"2026-12-20","checkout":"2026-12-21","nights":1,"guests":{"adults":2,"children":0,"infants":0},"checkin_time":"15:00","checkout_time":"11:00","within_booking_window":true,"bookable_until":"2027-03-01","available_room_count":13,"rooms":[{"room_id":179,"name":"[오션뷰] A-1","standard_guests":2,"max_guests":4,"available":true,"nights":1,"total_price_krw":42000,"room_price_krw":42000,"regular_price_krw":45000,"booking_url":"https://calendar.marginauto.kr/payment?co_id=yeosuthecclim&checkin=2026-12-20&checkout=2026-12-21&rooms=179%3A2%3A0%3A0&ref=ai-etc"},...
{"room_id":189,"name":"[오션뷰] 디럭스","standard_guests":2,"max_guests":6,"available":true,"nights":1,"total_price_krw":50000,"room_price_krw":50000,...},{"room_id":190,"name":"[오션뷰] 패밀리1","standard_guests":2,"max_guests":10,"available":true,"nights":1,"total_price_krw":70000,"room_price_krw":70000,"regular_price_krw":75000,...
"currency":"KRW","checked_at":"2026-12-01T14:14:48+09:00","how_to_book":"available=true 인 객실의 booking_url = 숙소 공식 예약 화면. 손님이 이름·연락처를 넣고 결제하면 예약이 확정됩니다(결제 전에는 방이 잡히지 않음). 환불 규정은 /stays/{stay_id} 의 refund_policy. (The booking is confirmed when the guest pays on booking_url.)"}
```
