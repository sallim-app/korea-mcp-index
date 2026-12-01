# me.wehome/stays

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://www.wehome.me/mcp`.


---

# 1회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_accommodations | `{"keyword":"인기"}` | 225건 검색됨. 판매량·순위 필드 없음(제목에 "Popular"가 붙은 숙소가 섞여 있을 뿐), rc=0 |
| 2 | get_smart_suggestions | `{"q":"인기"}` | 자동완성 문구 5개(지역·숙소명 제안), 판매량 정보 없음, rc=0 |

### 답변

이 서버로는 "많이 팔리는 상품"을 알 수 없습니다. 판매량·인기순위·거래 건수를 주는 도구가 없고, 응답에도 그런 필드가 없습니다.

제가 확인한 범위에서 말씀드릴 수 있는 것은 이것뿐입니다. "인기"로 검색하면 225건이 나오는데, 그중 일부 제목에 "Popular Accommodation" 같은 문구가 붙어 있습니다. 이것은 숙소 등록자가 붙인 홍보 문구이지 판매 실적이 아닙니다. 그래서 이 목록을 "잘 팔리는 숙소"로 받아들이시면 안 됩니다.

판매 순위가 필요하시면 이 서버 밖의 자료를 보셔야 합니다. 이 답변은 도구 출력에서만 근거를 가져왔습니다.

### 근거로 쓴 응답 발췌

```
### 225 Wehome stays found

| 2028266 | **[Family House] 10 guests / 4 super singles / 3 doubles / #Jamsil #KSPO Dome ... | Gangdong-gu, Seoul | ₩105,400 | House | 4.91 (45 reviews) | Yes | ...
| 10003277 | **[Popular Accommodation - Yeonhui's ONDO] Hongdae·Sinchon·Yeonnam / ... | Seodaemun-gu, Seoul | ₩145,000 | Villa | 4.78 (9 reviews) | Yes | ...
| 2021008 | **(Popular Accommodation) Seoul Forest Station Ttukseom Station Seongsu Station / ... | Seongdong-gu, Seoul | ₩165,700 | Apartment | 4.89 (124 reviews) | No | ...

*Showing 15 of 225. View more on [Wehome Search](...)

### Suggestions for "인기":

- [인기숙소- 연희의ONDO] 홍대·신촌·연남 | 연세대·세브란스 | 퀸베드3 | 최대6인
- (인기숙소) #서울숲역 #뚝섬역 #성수역 | 주차가능 | Stay Roah
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_accommodations | `{"keyword":"제주 숙소 예약"}` | 6건 검색됨(제주시, 하우스·펜션·오피스텔), rc=0 |
| 2 | get_smart_suggestions | `{"q":"예약 가능"}` | 제안 없음("No suggestions found"), rc=0 |

### 답변

이 서버가 주는 것은 **숙소 검색 결과와 상세 페이지 링크**입니다. 예약을 실행하는 도구는 없습니다. 도구는 두 개뿐이고, 그중 `search_accommodations`가 숙소를 찾아 주고 `get_smart_suggestions`는 지역·숙소명 자동완성만 줍니다.

검색 결과에 나오는 숙소 종류는 하우스(House), 펜션(Pension), 빌라(Villa), 아파트(Apartment), 오피스텔(Officetel)입니다. 지역은 서울·부산·제주 등으로 나왔습니다.

예약 가능 여부는 **"Instant Book" 열**로 알 수 있습니다. "Yes"는 즉시 예약 표시이고 "No"는 아닙니다. 다만 이 열이 실제 예약 가능 여부(객실 재고)를 보장하는지는 응답만으로 확인할 수 없습니다. 제가 본 결과 6건 중에서는 Instant Book이 "No"인 숙소가 다수였습니다.

요금은 1박 기준 원화(₩)로 표시됩니다. 예약은 각 숙소의 상세 링크(wehome.me/rooms/…)에서 하셔야 합니다. 이 서버로 날짜를 지정하거나 실제 예약을 넣을 수는 없습니다.

### 근거로 쓴 응답 발췌

```
### 6 Wehome stays found

| 2032705 | **Aewol Hyu Village (2024 Newly Built Private House) ...** | Jeju-si, Jeju | ₩159,800 | House | 4.93 (44 reviews) | No | [View Details](https://www.wehome.me/rooms/2032705?...) |
| 2035064 | **3-min Drive to Hyeopjae Beach / Private Year-Round Indoor Heated Pool ...** | Jeju-si, Jeju | ₩220,000 | Pension | 5 (23 reviews) | No | [View Details](https://www.wehome.me/rooms/2035064?...) |
| 2021401 | **Yunseul / Hangyeong-myeon / Hot Water Outdoor Bath / ...** | Jeju-si, Jeju | ₩110,000 | Officetel | 5 (4 reviews) | No | [View Details](https://www.wehome.me/rooms/2021401?...) |

### Suggestions for "예약 가능": (없음)
No suggestions found for your query.
```

---

---

# 2회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_accommodations | `{"keyword":"인기"}` | 225건 중 15건 표시, 판매량·순위 필드 없음, rc=0 |

### 답변

이 서버는 판매량이나 인기 순위를 주지 않습니다. 도구는 숙소 검색(키워드·요금·평점·즉시예약 여부)만 제공하고, 실제로 몇 건이 팔렸는지에 대한 값은 응답에 없습니다.

"인기"라는 키워드로 검색해 보면 제목 문자열이 "인기"와 맞는 숙소 225건이 나올 뿐입니다. 그 가운데 제목에 "Popular Accommodation" 표기가 붙은 숙소가 있긴 하지만, 이것은 판매 실적이 아니라 숙소 측이 제목에 적은 문구입니다. 응답에 있는 평점과 후기 수도 판매량과 같은 것이 아니므로 "많이 팔린다"의 근거로 쓰지 않았습니다.

판매 순위가 필요하면 이 서버 밖의 자료를 확인해야 합니다. 이 서버 안에서 할 수 있는 것은 지역이나 키워드를 정해 숙소를 찾고, 요금과 평점을 비교하는 일입니다.

### 근거로 쓴 응답 발췌

```
### 225 Wehome stays found

| ID | Title | Area | Price (Night) | Type | Rating (Reviews) | Instant Book | Link |
|---|---|---|---|---|---|---|---|
| 2021317 | **SweetGreen Quiet House / Double Station Area 1st Floor near Sinseoldong Station and Bomun Station** | Seongbuk-gu, Seoul | ₩140,000 | House | 4.97 (69 reviews) | No | [View Details](https://www.wehome.me/rooms/2021317?num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent) |
| 10003277 | **[Popular Accommodation - Yeonhui's ONDO] Hongdae·Sinchon·Yeonnam / Yonsei University·Severance / 3 Queen Beds / Up to 6 Guests** | Seodaemun-gu, Seoul | ₩145,000 | Villa | 4.78 (9 reviews) | Yes | [View Details](https://www.wehome.me/rooms/10003277?num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent) |

*Showing 15 of 225. View more on [Wehome Search](https://www.wehome.me/s?query=%EC%9D%B8%EA%B8%B0&num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent)*
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_accommodations | `{"keyword":"제주"}` | 18건 중 15건 표시, 전부 즉시예약 No, rc=0 |
| 2 | search_accommodations | `{"keyword":"인기"}` | (질문 1과 같은 호출) 즉시예약 Yes 숙소 5건 확인, rc=0 |

### 답변

이 서버로 찾을 수 있는 것은 국내 숙소입니다. 응답에 나온 숙소 종류는 House(주택), Villa(빌라), Pension(펜션), Officetel(오피스텔), Apartment(아파트)입니다. 예를 들어 제주 키워드 검색에서는 18건이 나왔고, 서울·부산 쪽에도 숙소가 많이 있습니다.

확인할 수 있는 항목은 다음과 같습니다.
- 숙소 이름과 지역(구·시 단위)
- 1박 요금(원화)
- 종류, 평점과 후기 수
- 즉시예약(Instant Book) 여부 — Yes/No로 표시됨
- 숙소 상세 페이지 링크

예약 자체는 이 서버 도구로 할 수 없습니다. 이 서버의 도구에는 예약을 실행하는 기능이 없고, 응답 링크는 숙소 상세 페이지(wehome.me/rooms/ID)로 연결됩니다. 예약은 그 페이지에서 진행해야 합니다.

날짜별 빈방 여부도 이 응답에서는 확인되지 않았습니다. 두 번의 호출 모두 날짜 인자를 넣지 않았고, 응답에는 빈방 상태 필드가 없습니다. 즉시예약 Yes 숙소를 고르면 예약 절차가 더 짧을 수 있으나, 실제 가능 날짜는 상세 페이지에서 직접 확인해야 합니다.

### 근거로 쓴 응답 발췌

```
### 18 Wehome stays found

| ID | Title | Area | Price (Night) | Type | Rating (Reviews) | Instant Book | Link |
|---|---|---|---|---|---|---|---|
| 2032705 | **Aewol Hyu Village (2024 Newly Built Private House) Duplex, Countryside, Value for money, Projector, Primavera Towels, Late check-out at 12 PM** | Jeju-si, Jeju | ₩159,800 | House | 4.93 (44 reviews) | No | [View Details](https://www.wehome.me/rooms/2032705?num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent) |
| 2035064 | **3-min Drive to Hyeopjae Beach / Private Year-Round Indoor Heated Pool / Family Trip / Ocean View / Rooftop / Sunset / Liverpool-Unit 201** | Jeju-si, Jeju | ₩220,000 | Pension | 5 (23 reviews) | No | [View Details](https://www.wehome.me/rooms/2035064?num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent) |

*Showing 15 of 18. View more on [Wehome Search](https://www.wehome.me/s?query=%EC%A0%9C%EC%A3%BC&num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent)*
```

```
| 2016843 | **#Up to 12 people based on 4 people#Free parking/EV charging#Family trip #Motion bed & beam screen#3-story private house#Optimal transportation for Busan tourism** | Nam-gu, Busan | ₩290,000 | House | 4.99 (70 reviews) | Yes | [View Details](https://www.wehome.me/rooms/2016843?num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent) |
| 2032016 | **2 Min to Amsa Station / Hangang Park / KSPO DOME / Lotte World / Jamsil Baseball Stadium / Amsa General Market / Asan Medical Center** | Gangdong-gu, Seoul | ₩95,000 | House | 5 (39 reviews) | Yes | [View Details](https://www.wehome.me/rooms/2032016?num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent) |
```

---

---

# 3회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_accommodations | `{"keyword": "인기"}` | 224건 검색, 상위 15건 표시. 판매량·판매순 정보는 응답에 없음, rc=0 |

### 답변

이 서버로는 "많이 팔리는 상품"을 확인할 수 없습니다. 판매량이나 판매 순위를 주는 도구가 없고, 응답에도 예약 건수·판매 순위 필드가 없습니다.

"인기"라는 키워드로 검색하면 224개 숙소가 나오지만, 이것은 판매순이 아니라 키워드에 걸린 목록입니다. 목록 제목 중 일부에 "Popular Accommodation"이라는 문구가 붙어 있는데, 이는 숙소 호스트가 제목에 적은 표현이라 실제 판매량을 뜻하지 않습니다.

판매 순위가 필요하면 이 서버 밖의 확인이 필요합니다. 참고로 검색 결과 중 리뷰 수가 많은 숙소는 서울 성수(Apartment, 리뷰 124건, 4.89)와 서울 관악 등이 있었지만, 리뷰 수가 판매량을 뜻한다고 볼 근거는 없습니다.

### 근거로 쓴 응답 발췌

```
### 224 Wehome stays found

| 2021008 | **(Popular Accommodation) Seoul Forest Station Ttukseom Station Seongsu Station / Parking available / Stay Roah** | Seongdong-gu, Seoul | ₩165,700 | Apartment | 4.89 (124 reviews) | No | [View Details](https://www.wehome.me/rooms/2021008?num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent) |
| 10003277 | **[Popular Accommodation - Yeonhui's ONDO] Hongdae·Sinchon·Yeonnam / Yonsei University·Severance / 3 Queen Beds / Up to 6 Guests** | Seodaemun-gu, Seoul | ₩145,000 | Villa | 4.78 (9 reviews) | Yes | [View Details](https://www.wehome.me/rooms/10003277?num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent) |

*Showing 15 of 224. View more on [Wehome Search](https://www.wehome.me/s?query=%EC%9D%B8%EA%B8%B0&num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent)*
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | get_smart_suggestions | `{"q": "제주"}` | 지역·숙소명 추천 6건(제주시 오션뷰 하우스, 제주모도1·2 독채 등), rc=0 |

(질문 1에서 호출한 search_accommodations 결과도 근거로 씀, rc=0)

### 답변

이 서버로 예약할 수 있는 것은 **국내 숙소**입니다. 검색 결과에 나온 숙소는 대부분 독채 하우스이고, 빌라·아파트형 숙소도 일부 있었습니다. 검색으로 확인된 지역은 서울·부산입니다(제주는 추천 검색어에만 나왔고 숙소 목록은 받지 못함).

- 검색으로 숙소를 찾을 수 있습니다. 예: 서울 강동구·성북구·마포구 근처, 부산 광안리·수영구 등.
- 숙소마다 1박 요금(원화)이 표시됩니다. 예: 서울 강동구 ₩95,000, 부산 남구 3층 독채(최대 12명) ₩290,000.
- "Instant Book" 표시가 Yes인 숙소는 즉시 예약 가능으로 표시된 것입니다. 받은 상위 15건 중 Yes는 4건이었습니다(2032016, 2028266, 10003277, 2016843). 224건 전체의 비율은 알 수 없습니다.
- 예약 자체는 이 도구들로 처리할 수 없습니다. 각 숙소의 "View Details" 링크에서 웹사이트 상세 페이지로 이동해 예약합니다.
- 지역명이 애매하면 get_smart_suggestions로 지역·숙소명 후보를 받을 수 있습니다(제주 검색 시 제주시 오션뷰 하우스, 제주모도 독채 등).

확인하지 못한 것: 예약 가능 여부의 실시간 재고, 날짜별 가격, 예약 확정 절차는 이 도구들의 응답에 없어 답할 수 없습니다.

### 근거로 쓴 응답 발췌

```
### Suggestions for "제주":

- 제주
- 제주로와
- [제주시] 제주바다와 항만뷰가 매력적인 오션뷰 하우스 #제주공항10분거리#9층
- 제주모도1 야외 온수 미니수영장 37평 독채
- 제주모도2 야외 온수 미니수영장 37평 독채
- 제주 힐링 하우스 복층 독채

### 224 Wehome stays found

| ID | Title | Area | Price (Night) | Type | Rating (Reviews) | Instant Book | Link |
|---|---|---|---|---|---|---|---|
| 2032016 | **2 Min to Amsa Station / Hangang Park / KSPO DOME / Lotte World / Jamsil Baseball Stadium / Amsa General Market / Asan Medical Center** | Gangdong-gu, Seoul | ₩95,000 | House | 5 (39 reviews) | Yes | [View Details](https://www.wehome.me/rooms/2032016?num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent) |
| 2016843 | **#Up to 12 people based on 4 people#Free parking/EV charging#Family trip #Motion bed & beam screen#3-story private house#Optimal transportation for Busan tourism** | Nam-gu, Busan | ₩290,000 | House | 4.99 (70 reviews) | Yes | [View Details](https://www.wehome.me/rooms/2016843?num_adults=1&utm_source=wehome_mcp&utm_medium=ai_agent) |
```

---
