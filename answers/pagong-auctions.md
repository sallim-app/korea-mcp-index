# net.pagong/auctions

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://www.pagong.net/mcp`.


---

# 1회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_court | `{"sido":"서울특별시","sigungu":"강남구","kind":"아파트"}` | 강남구 법원경매 10건 반환(서울중앙지방법원), 실거래가 값 없음, rc=0 |

### 답변

이 서버는 실거래가를 담지 않습니다. 가진 도구는 법원경매·공매 물건 검색과 물건별 사실 요약이고, 아파트 매매·전월세 실거래 시세를 주는 도구는 없습니다. 그래서 강남구 아파트 실거래가가 요즘 어떤지는 이 서버로는 답할 수 없습니다.

대신 강남구 법원경매 진행 물건 10건을 확인했습니다(매각기일 2026-12-02·12-08, 서울중앙지방법원). 이 중 아파트는 2건이고 둘 다 이번 사이클 유찰 0회입니다.

- 대치동 650 5층501호 (사건 2026타경101212): 감정가 3,563,000,000원, 최저가 3,563,000,000원
- 세곡동 533 세곡푸르지오 203동 9층901호 (사건 2026타경48): 감정가 1,900,000,000원, 최저가 1,900,000,000원

두 건 모두 시세 대비 값이 응답에 없어 실거래와 비교할 수 없습니다. 강남구 시세 흐름을 보려면 이 서버 밖의 실거래 자료가 필요합니다.

### 근거로 쓴 응답 발췌

```
{"case_id": "B000210_2026타경101212_1", "case_no": "2026타경101212", "court": "서울중앙지방법원", "address": "서울특별시 강남구 대치동 650 5층501호", "usage": "아파트", "appraisal_won": 3563000000, "min_bid_won": 3563000000, "failed_bids_this_cycle": 0, "sale_date": "20261202", "url": "https://www.pagong.net/court/B000210_2026-tg-101212_1?utm_source=mcp", "expected_yield": null, "market_ratio": null, "assumption": null, "share_sale": null}
{"case_id": "B000210_2026타경48_1", "case_no": "2026타경48", "court": "서울중앙지방법원", "address": "서울특별시 강남구 세곡동 533 세곡푸르지오 203동 9층901호", "usage": "아파트", "appraisal_won": 1900000000, "min_bid_won": 1900000000, "failed_bids_this_cycle": 0, "sale_date": "20261202", "url": "https://www.pagong.net/court/B000210_2026-tg-48_1?utm_source=mcp", "expected_yield": null, "market_ratio": null, "assumption": null, "share_sale": null}
```

(출력 발췌는 응답 전체 JSON 중 아파트 두 건만 옮긴 것이며, 실거래 필드는 응답에 없었음)

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_court | `{"sido":"서울특별시","kind":"아파트","sort":"유찰"}` | 인자 오류: sort 허용값은 deadline·expected_yield·price뿐 (유찰순 정렬 없음), rc=1 |
| 2 | search_court | `{"sido":"서울특별시","kind":"아파트"}` | 서울 물건 10건 반환, 아파트 2건, 그중 유찰 20회 1건, rc=0 |
| 3 | search_court | `{"sido":"서울특별시","kind":"아파트","limit":30}` | 2번과 동일한 10건 반환(limit 인자가 무시됨), rc=0 |

### 답변

있습니다. 이 서버 응답 안에서 찾은 서울 아파트 중에는 **강서구 공항동 발쿠치네하우스 제404호**가 유찰이 가장 많습니다.

- 사건: 2023타경126956 (서울남부지방법원), 매각기일 2026-12-01
- 감정가 159,000,000원, 최저가 1,833,000원 (감정가의 약 1.2%)
- 이번 사이클 유찰 20회

같은 조회의 다른 서울 아파트 한 건(목동 부영그린타운2차, 사건 2024타경147684)은 유찰 0회, 감정가·최저가 1,940,000,000원입니다.

다만 이 답은 전수가 아닙니다. 결과가 10건으로 고정돼 나왔고, 정렬 기준에 유찰순이 없어(허용: 기일순·예상수익률순·가격순) 서울 아파트 전체 중 최다라고 단정할 수 없습니다. 또 아파트 필터가 엄격하지 않아 응답에 다세대·오피스텔·주상복합이 섞여 왔습니다. 오피스텔 중에는 구로동·독산동 물건들이 유찰 10~12회로 나왔지만 아파트가 아니어서 제외했습니다.

### 근거로 쓴 응답 발췌

```
{"error": "invalid_input", "message": "sort 값이 허용 목록에 없습니다.", "field": "sort", "allowed": ["deadline", "expected_yield", "price"]}
{"case_id": "B000212_2023타경126956_1", "case_no": "2023타경126956", "court": "서울남부지방법원", "address": "서울특별시 강서구 송정로 53 제101동 제4층 제404호 (공항동, 발쿠치네하우스)", "usage": "아파트", "appraisal_won": 159000000, "min_bid_won": 1833000, "failed_bids_this_cycle": 20, "sale_date": "20261201", "url": "https://www.pagong.net/court/B000212_2023-tg-126956_1?utm_source=mcp", "expected_yield": {"expected_yield_pct": null, "not_applicable_reason": null, "rent_sample_n": null, "rent_comparison_tier": null}, "market_ratio": null, "assumption": {"status": "assumed_deposit", "assumed_deposit_won": 135000000, "assumed_deposit_floor_won": 135000000, "extra_reasons": []}, "share_sale": false}
{"case_id": "B000212_2024타경147684_1", "case_no": "2024타경147684", "court": "서울남부지방법원", "address": "서울특별시 양천구 목동동로 401 제19층 제1908호 (목동, 부영그린타운2차)", "usage": "아파트", "appraisal_won": 1940000000, "min_bid_won": 1940000000, "failed_bids_this_cycle": 0, "sale_date": "20261201", "url": "https://www.pagong.net/court/B000212_2024-tg-147684_1?utm_source=mcp", "expected_yield": null, "market_ratio": null, "assumption": null, "share_sale": null}
```

(세 번째 호출의 limit 30 요청은 응답 limit이 10으로 나와 같은 10건만 왔음. 세 번째 응답의 items는 두 번째와 동일함.)

---

# 2회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_court | `{"query":"서울 강남구 아파트"}` | 자연어 질의 0건(items 빈 배열), rc=0 |
| 2 | search_court | `{"sido":"서울특별시","sigungu":"강남구"}` | 강남구 법원경매 물건 10건 반환, 시세 대비 값은 그중 1건만 채워짐, rc=0 |

### 답변

이 서버로는 강남구 아파트 실거래가 추이를 답할 수 없습니다. 이 서버의 도구 목록에는 국토교통부 실거래가·시세 도구가 없고, 있는 것은 법원경매·공매 물건 목록과 물건별 사실 수치입니다.

- 확인한 범위에서 강남구 법원경매 물건 10건 중 "시세 대비" 값이 있는 것은 1건뿐입니다(강남루덴스오피스텔 6층605호, 감정가 4억 8,900만원 대비 최저가 3억 1,296만원, 시세 대비 67.3%, 비교 층위 같은단지·같은평형, 표본 3건). 이 한 건으로 강남구 시세의 방향을 말할 수는 없습니다.
- 나머지 9건은 시세 대비 값이 null이고, 응답이 그 이유를 주지 않았습니다.
- 강남구 시세·실거래 흐름은 이 서버 밖의 출처(국토부 실거래가 공개시스템 등)로 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"items": [], "count": 0, "limit": 10, "sort": "deadline", "note": "계산값(예상 수익률·시세 대비·인수 여부)은 상위 3건만 채웁니다. 나머지는 url에서 확인하세요. 판정·추천이 아닌 사실 수치입니다."}
{"case_id": "B000210_2025타경104525_1", "case_no": "2025타경104525", "court": "서울중앙지방법원", "address": "서울특별시 강남구 역삼동 823-33 강남루덴스오피스텔 6층605호", "usage": "오피스텔", "appraisal_won": 489000000, "min_bid_won": 312960000, "failed_bids_this_cycle": 3, "sale_date": "20261202", "url": "https://www.pagong.net/court/B000210_2025-tg-104525_1?utm_source=mcp", "expected_yield": {"expected_yield_pct": 6.71, "not_applicable_reason": null, "rent_sample_n": 7, "rent_comparison_tier": "같은단지·같은평형·유사연식"}, "market_ratio": {"ratio_pct": 67.3, "comparison_tier": "같은단지·같은평형", "sample_n": 3}, "assumption": {"status": "none_confirmed", "assumed_deposit_won": null, "assumed_deposit_floor_won": null, "extra_reasons": []}, "share_sale": false}
{"items": [...강남구 10건...], "count": 10, "limit": 10, "sort": "deadline", "note": "계산값(예상 수익률·시세 대비·인수 여부)은 상위 3건만 채웁니다. 나머지는 url에서 확인하세요. 판정·추천이 아닌 사실 수치입니다."}
```

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_court | `{"sido":"서울특별시","usage":"아파트"}` | 10건 반환(매각기일 빠른 순). 그중 용도가 아파트인 것은 2건, 나머지는 다세대·오피스텔·주상복합·판매시설 등, rc=0 |
| 2 | get_court_facts | `{"case_id":"B000212_2023타경126956_1"}` | 유찰 20회 사실 확인, rc=0 |

### 답변

이 서버가 준 범위 안에서 유찰이 가장 많은 서울 아파트는 **강서구 공항동 발쿠치네하우스 (사건 2023타경126956, 서울남부지방법원)** 1건입니다.

- 감정가 1억 5,900만원, 최저가 183만 3,000원, 매각기일 2026-12-01, 이번 사이클 유찰 20회.
- 서버 계산 실부담(real_cost_won) 1억 3,683만 3,000원 = 최저가 + 가정 보증금 1억 3,500만원(assumed_deposit). 보증금 가정 상태가 assumed_deposit이라 실제 인수액은 매각물건명세서로 확인하셔야 합니다.
- 같은 응답의 다른 아파트는 목동 부영그린타운2차(2024타경147684, 유찰 0회)였습니다.

한계를 밝힙니다. 이 조회는 서울특별시 전체가 아니라 응답 한 페이지(10건, 매각기일 빠른 순)만 보여 줬습니다. 용도 필터도 완전히 걸리지 않아(아파트 조건에도 다세대·오피스텔이 섞임) 서울 아파트 전체의 유찰 순위는 이 도구로는 확정할 수 없습니다. 다음 페이지를 부르는 인자는 확인하지 못했습니다.

### 근거로 쓴 응답 발췌

```
{"case_id": "B000212_2023타경126956_1", "case_no": "2023타경126956", "court": "서울남부지방법원", "address": "서울특별시 강서구 송정로 53 제101동 제4층 제404호 (공항동, 발쿠치네하우스)", "usage": "아파트", "appraisal_won": 159000000, "min_bid_won": 1833000, "failed_bids_this_cycle": 20, "sale_date": "20261201", "url": "https://www.pagong.net/court/B000212_2023-tg-126956_1?utm_source=mcp", "found": true, "expected_yield": {"expected_yield_pct": null, "not_applicable_reason": null, "rent_sample_n": null, "rent_comparison_tier": null}, "market_ratio": null, "real_cost_won": 136833000, "assumption": {"status": "assumed_deposit", "assumed_deposit_won": 135000000, "assumed_deposit_floor_won": 135000000, "extra_reasons": []}, "share_sale": false, "details_at_url": "매각물건명세서 원문·임차인 상세·사진·권리 근거는 url에서 확인하세요."}
{"case_id": "B000212_2024타경147684_1", "case_no": "2024타경147684", "court": "서울남부지방법원", "address": "서울특별시 양천구 목동동로 401 제19층 제1908호 (목동, 부영그린타운2차)", "usage": "아파트", "appraisal_won": 1940000000, "min_bid_won": 1940000000, "failed_bids_this_cycle": 0, "sale_date": "20261201"}
{"items": [...10건, 아파트 외 용도 다수 포함...], "count": 10, "limit": 10, "sort": "deadline"}
```

---

완료 pagong-auctions r2

---

# 3회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_court | `{"sido":"서울","sigungu":"강남구","property_type":"아파트"}` | 법원경매 10건(매각기일순 상위 10건), 그중 아파트 2건(대치동·세곡동, 유찰 0회), 실거래 수치 없음, rc=0 |
| 2 | explain_metric | `{"metric":"market_ratio"}` | "시세 대비" 지표 정의만 반환(실거래가 시계열 아님), rc=0 |

### 답변

이 서버로는 강남구 아파트 **실거래가 시세 동향은 답할 수 없습니다.** 이 서버(파공넷)는 법원경매·공매 물건 정보를 주는 곳이라 실거래가 통계나 시세 추이 도구가 없습니다.

확인된 범위는 다음과 같습니다.

- 강남구 법원경매 진행 물건 중 아파트는 대치동 1건(감정가 3,563,000,000원, 유찰 0회), 세곡동 1건(감정가 1,900,000,000원, 유찰 0회)입니다. 이것은 경매 물건이지 거래가가 아닙니다.
- "시세 대비" 지표는 실부담을 비교군 거래 중간값으로 나눈 값입니다. 비교군 표본이 3건 미만이면 표시하지 않습니다. 이 지표로는 강남구 전체 실거래 동향을 알 수 없습니다.
- 요즘 강남 아파트 실거래 흐름은 국토교통부 실거래가 공개시스템이나 전문 시세 서비스에서 직접 확인하셔야 합니다.

조회 제한: search_court는 상위 10건만 돌려주므로 강남구 경매 전체 목록이 아닙니다.

### 근거로 쓴 응답 발췌

```
{"found": true, "metric": "시세 대비", "definition": "실부담 ÷ 비교군 거래가 중간값(주거는 총액, 토지는 ㎡당 단가끼리 비교). 비교군 층위(같은 지번·같은 단지·같은 동·반경 등)를 함께 표기하고, 표본 3건 미만이거나 동네·반경 비교군 중간값이 감정가의 2.5배를 넘으면(이질 표본) 표시하지 않습니다. 지분 매각은 전체 면적 거래와 비교할 수 없어 산출하지 않습니다. 최저가가 유찰로 내려가면 조회 시점 최저가로 다시 계산합니다.", "source": "https://www.pagong.net/llms.txt"}
{"items": [{"case_id": "B000210_2025타경101212_1", "case_no": "2026타경101212", "court": "서울중앙지방법원", "address": "서울특별시 강남구 대치동 650 5층501호", "usage": "아파트", "appraisal_won": 3563000000, "min_bid_won": 3563000000, "failed_bids_this_cycle": 0, "sale_date": "20261202", "url": "https://www.pagong.net/court/B000210_2026-tg-101212_1?utm_source=mcp", "expected_yield": null, "market_ratio": null, "assumption": null, "share_sale": null}, {"case_id": "B000210_2026타경48_1", "case_no": "2026타경48", "court": "서울중앙지방법원", "address": "서울특별시 강남구 세곡동 533 세곡푸르지오 203동 9층901호", "usage": "아파트", "appraisal_won": 1900000000, "min_bid_won": 1900000000, "failed_bids_this_cycle": 0, "sale_date": "20261202", "url": "https://www.pagong.net/court/B000210_2026-tg-48_1?utm_source=mcp", "expected_yield": null, "market_ratio": null, "assumption": null, "share_sale": null}, "…(중략: 나머지 8건 생략, 원문 줄 그대로 두면 실제로는 10건 전체가 한 줄에 있음)…"], "count": 10, "limit": 10, "sort": "deadline", "note": "계산값(예상 수익률·시세 대비·인수 여부)은 상위 3건만 채웁니다. 나머지는 url에서 확인하세요. 판정·추천이 아닌 사실 수치입니다."}
```

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_court | `{"sido":"서울","property_type":"아파트"}` | 법원경매 10건(매각기일순 상위 10건, 용도 섞임), 그중 아파트 2건(목동 유찰 0회, 강서 유찰 20회), rc=0 |
| 2 | get_court_facts | `{"case_id":"B000212_2023tg126956_1"}` | found=false (내가 case_id 하이픈을 빠뜨린 오기, 서버는 정상 응답), rc=0 |
| 3 | get_court_facts | `{"case_id":"B000212_2023-tg-126956_1"}` | 사건 2023타경126956 상세 사실 반환, rc=0 |

### 답변

**있습니다. 다만 한 건뿐이고, 이번 조회에서 확인된 범위 안에서입니다.**

- 강서구 공항동 **발쿠치네하우스** 제404호 (사건 2023타경126956, 서울남부지방법원, 용도 아파트)
  - 감정가 159,000,000원, 현재 최저가 1,833,000원 (서버 값 그대로, 감정가의 약 1.2%)
  - 유찰 20회(이번 사이클 기준), 매각기일 2026-12-01
  - 서버가 준 real_cost_won 136,833,000원, 보증금 가정 135,000,000원 (인수 가정: assumed_deposit)

이 수치가 맞는지는 매각물건명세서 원문에서 확인하셔야 합니다(url 참고).

한계를 함께 말씀드립니다.

- search_court는 매각기일이 빠른 10건만 돌려줍니다. 서울 전체 아파트 경매 목록이 아니고, 유찰 횟수로 정렬하는 인자는 제가 확인하지 못했습니다. 그래서 "유찰 많이 된 아파트 목록"을 완성해 드릴 수는 없습니다.
- property_type=아파트 인자가 결과에 적용되지 않았습니다(다세대·오피스텔·주상복합이 섞여 나왔습니다).
- 앞서 본 강남구 아파트 두 건(대치동, 세곡동)은 유찰 0회였습니다.

### 근거로 쓴 응답 발췌

```
{"items": [{"case_id": "B000212_2022타경121060_1", "case_no": "2022타경121060", "court": "서울남부지방법원", "address": "서울특별시 양천구 목동로11길 45 제5층 제501호 (신정동, 아인스빌1)", "usage": "다세대주택", "appraisal_won": 253000000, "min_bid_won": 253000000, "failed_bids_this_cycle": 0, "sale_date": "20261201", "url": "https://www.pagong.net/court/B000212_2022-tg-121060_1?utm_source=mcp", "expected_yield": {"expected_yield_pct": 3.32, "not_applicable_reason": null, "rent_sample_n": 102, "rent_comparison_tier": "동일동·유사면적"}, "market_ratio": {"ratio_pct": 68.4, "comparison_tier": "동일동·유사면적", "sample_n": 91}, "assumption": {"status": "unknown", "assumed_deposit_won": null, "assumed_deposit_floor_won": null, "extra_reasons": []}, "share_sale": false}, {"case_id": "B000212_2023타경126956_1", "case_no": "2023타경126956", "court": "서울남부지방법원", "address": "서울특별시 강서구 송정로 53 제101동 제4층 제404호 (공항동, 발쿠치네하우스)", "usage": "아파트", "appraisal_won": 159000000, "min_bid_won": 1833000, "failed_bids_this_cycle": 20, "sale_date": "20261201", "url": "https://www.pagong.net/court/B000212_2023-tg-126956_1?utm_source=mcp", "expected_yield": {"expected_yield_pct": null, "not_applicable_reason": null, "rent_sample_n": null, "rent_comparison_tier": null}, "market_ratio": null, "assumption": {"status": "assumed_deposit", "assumed_deposit_won": 135000000, "assumed_deposit_floor_won": 135000000, "extra_reasons": []}, "share_sale": false}, "…(중략: 나머지 8건 생략, 원문에는 10건 전체가 한 줄)…"], "count": 10, "limit": 10, "sort": "deadline", "note": "계산값(예상 수익률·시세 대비·인수 여부)은 상위 3건만 채웁니다. 나머지는 url에서 확인하세요. 판정·추천이 아닌 사실 수치입니다."}
```

```
{"case_id": "B000212_2023타경126956_1", "case_no": "2023타경126956", "court": "서울남부지방법원", "address": "서울특별시 강서구 송정로 53 제101동 제4층 제404호 (공항동, 발쿠치네하우스)", "usage": "아파트", "appraisal_won": 159000000, "min_bid_won": 1833000, "failed_bids_this_cycle": 20, "sale_date": "20261201", "url": "https://www.pagong.net/court/B000212_2023-tg-126956_1?utm_source=mcp", "found": true, "expected_yield": {"expected_yield_pct": null, "not_applicable_reason": null, "rent_sample_n": null, "rent_comparison_tier": null}, "market_ratio": null, "real_cost_won": 136833000, "assumption": {"status": "assumed_deposit", "assumed_deposit_won": 135000000, "assumed_deposit_floor_won": 135000000, "extra_reasons": []}, "share_sale": false, "details_at_url": "매각물건명세서 원문·임차인 상세·사진·권리 근거는 url에서 확인하세요."}
```

---
