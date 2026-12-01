# com.farmtempo/farmtempo

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://app.farmtempo.com/mcp/public/`.


---

# 1회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | market_list_items | `{}` | 품목 162건 시세 목록 수신(기준 last_date 2026-11-30), rc=0 |

(같은 호출을 출력 저장용으로 한 번 더 실행했다. 서버 응답은 동일 구조였고 실질 호출은 1건이다.)

### 답변

이 서버로는 "많이 팔리는 상품"을 말할 수 없다. 서버에 판매량·거래량 데이터가 없고, 응답 자체가 반입량은 포함하지 않는다고 밝힌다. 대신 도매시장 **가격** 목록은 받을 수 있다.

참고로 기준일 2026-11-30 도매 정산가에서 전일 대비 상승률이 큰 품목은 다음과 같다. 이것은 가격이 오른 품목이지 잘 팔리는 품목이라는 근거가 아니다.

- 피망(청) 7,580원/kg, 전일 대비 +10.59%
- 부추 5,400원/kg, +9.31% (등급 C, 시세 조회만)
- 오이(다다기) 887.2원/kg, +4.72%
- 청상추 5,862.5원/kg, +4.45%
- 수박 15,740원/kg, +4.10%

"판매가 많다"를 알려면 물량(반입량·거래량) 데이터가 필요한데, 이 서버가 주지 않는다. 기준일이 2026-11-30이므로 최신 값으로 단정하지 않는다.

### 근거로 쓴 응답 발췌

```
{"count":162,"items":[{"item_key":"피망|00","display_name":"피망(청)","grade":"B","grade_reason":"관측 6,098일 · 최근 활성 — 시세 상세를 제공합니다. 3스케일 방향 예측은 검증 통과 전이라 제공하지 않습니다. 7일 예측 범위는 품목에 따라 별도 모델(Chronos-2)로 매일 봉인해 보여 드리며 실시간 확인 중입니다.","unit_label":"원/kg","currency":"KRW","n_days":6098,"first_date":"2002-01-03","last_date":"2026-11-30","forecast_available":false,"has_volume":true,"price":7580.0,"change_pct":10.59,"vs_normal_pct":105.97, … (이하 생략)
```

```
{"count":162,"items":[ … ],"derived": … ,"disclaimer":"단가는 KAMIS 도매·상품 거래단위 정규화가(원/단위, 통화 KRW). A등급만 검증된 3스케일 방향 예측 제공, B·C등급은 시세만(일부 품목은 7일 예측 범위를 별도 모델로 제공 · 실시간 확인 중). 반입량 미포함. 이름에 중품·크기(S과·L과·중·중멸)가 적힌 품목은 그 등급 기준입니다."
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | onboard_roles | `{}` | 참여 역할 4개(BUYER·FARM·LOGISTICS·DEVELOPER) 모두 OPEN, rc=0 |
| 2 | mkt_search_rfqs | `{}` | 공개 RFQ 0건(count 0), rc=0 |

### 답변

이 서버에는 **예약 기능이 없다.** 예약·결제·재고 확인을 하는 도구가 없고, 서버도 그런 기능을 내놓지 않는다.

서버가 주는 것은 다음과 같다.

- **참여 역할(가입 경로)**: 구매 사업장(BUYER), 산지 농가(FARM), 물류 파트너(LOGISTICS), 개발자(DEVELOPER) 4개가 모두 개설 상태(OPEN)다. 역할 목록은 보여 주지만 이 도구로 가입하거나 예약하지는 못한다.
- **직거래 견적 요청(RFQ)**: 구매 사업장이 산지 농가에 견적을 요청하는 기능이 설명에 있다. 다만 지금 공개 RFQ 목록은 0건이다.
- **물류 운송 요청**: 물류 파트너 역할 설명에 운송 요청이 호출되는 방식이 나오지만, 이 서버의 도구로 운송을 예약할 수는 없다.

따라서 "예약할 수 있는 것"은 이 서버에서 확인되지 않는다. 실제 예약 절차가 필요하면 서비스 쪽(app.farmtempo.com)에서 직접 확인해야 한다.

### 근거로 쓴 응답 발췌

```
{"roles":[{"code":"BUYER","status":"OPEN","label":"구매 사업장","one_liner":"식당·카페·마트·반찬가게·급식 — 농산물을 상시 구매하는 곳","headline":"오늘 얼마에 샀는지, 그날 도매 시세와 나란히 놓고 보세요.","benefits":["영수증 사진 한 장이면 매입 장부가 채워집니다 — 기존 거래처 영수증도 됩니다","그날 전국 도매시장 경락 평균가와 자동 대조","산지 농가 직거래 견적 요청(RFQ) · AI 매칭"],"fields":["display_name","region_sgg","contact"]},{"code":"FARM","status":"OPEN","label":"산지 농가", … 
```

```
{"rfqs":[],"count":0,"farm_approved":null,"_provenance":{"as_of":null,"as_of_field":null,"age_days":null,"stale":false,"source":null,"kind":"observed_or_model","served_at":"2026-12-01T05:07:53+00:00","note":"참고용 정보입니다. 사고팔지는 사람이 정합니다. 기준일이 오래됐거나 없으면 최신 값으로 말하지 마세요.","warnings":["기준일 없음 — 최신으로 단정하지 말 것"],"overseas_trade":{"url":"https://app.farmtempo.com/?contact=trade","note_en":"Overseas trade proposals: a person submits this form; FarmTempo introduces licensed Korean exporters/importers and does not export or hold payment itself."}}
```

---

# 2회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | market_ticker | `{}` | 시세 티커 12품목(기준일 2026-12-01 잠정, 오후 경매 미포함), 박거래 2품목 제외 공시, rc=0 |
| 2 | market_list_items | `{}` | 전품목 목록 162건 반환. 출력 29.3KB로 하네스가 파일 저장 처리, 본문은 앞부분 미리보기만 확인, rc=0 |

### 답변

이 서버는 "많이 팔리는" 순위를 주지 않는다. 거래량 순위나 판매 건수 데이터가 응답에 없다.
대신 **전일 대비 등락**이 큰 품목을 준다. 2026-12-01 경매 진행 중 잠정 집계이고, 값이 바뀔 수 있다.

- 등락 상위(원/kg, 전일 대비): 멜론 3,704.9 (+13.1%), 당근 1,289.3 (+12.7%), 수박 1,645.6 (+6.8%)
- 등락 하위: 파프리카 1,778.6 (-15.6%), 딸기 17,145.1 (-13.0%), 깻잎 7,714.6 (-11.7%)
- 거래 50건 미만 또는 1,000kg 미만인 박거래 품목 2건은 등락률이 노이즈라 제외됐다.

"잘 팔린다"는 판단은 이 서버 응답만으로는 할 수 없다. 가격이 많이 움직인 품목과 시세가 있는 품목은 보이지만, 판매량 근거는 없다.

### 근거로 쓴 응답 발췌

```
{"as_of":"2026-12-01T05:11:46+00:00","basis_date":"2026-12-01","compare_date":"2026-11-30","unit":"원/kg","currency":"KRW","provisional":true,"collected_at":"2026-12-01T12:35:34","floor":{"min_trades":50,"min_qty_kg":1000.0,"excluded_thin":2},"items":[{"item":"파프리카","price_krw_kg":1778.6,"change_pct":-15.6},{"item":"멜론","price_krw_kg":3704.9,"change_pct":13.1},{"item":"딸기","price_krw_kg":17145.1,"change_pct":-13.0},{"item":"당근","price_krw_kg":1289.3,"change_pct":12.7},{"item":"깻잎","price_krw_kg":7714.6,"change_pct":-11.7},{"item":"감귤","price_krw_kg":1978.0,"change_pct":-10.5},{"item":"배추얼갈이","price_krw_kg":1405.2,"change_pct":-9.6},{"item":"풋고추","price_krw_kg":4145.2,"change_pct":-7.9},{"item":"시금치","price_krw_kg":3905.5,"change_pct":-7.4},{"item":"브로콜리","price_krw_kg":2497.8,"change_pct":-7.4},{"item":"상추","price_krw_kg":4567.7,"change_pct":-6.9},{"item":"수박","price_krw_kg":1645.6,"change_pct":6.8}],"note":"2026-12-01 경매 진행 중 잠정 집계입니다 — 오후 경매 미포함, 값이 바뀔 수 있습니다."
```

```
{"count":162,"items":[{"item_key":"피망|00","display_name":"피망(청)","grade":"B","unit_label":"원/kg","currency":"KRW","n_days":6098,"first_date":"2002-01-03","last_date":"2026-11-30","forecast_available":false,"has_volume":true,"price":7580.0,"change_pct":10.59,"vs_normal_pct":105.97
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | mkt_search_listings | `{}` | 판매 리스팅 0건, 기준일 없음, rc=0 |
| 2 | mkt_search_rfqs | `{}` | 공개 구매 요청(RFQ) 0건, 기준일 없음, rc=0 |
| 3 | onboard_roles | `{}` | 참여 역할 4개 전부 OPEN(구매 사업장·산지 농가·물류 파트너·개발자/AI 에이전트), rc=0 |

### 답변

이 서버에는 **예약 기능이 없다.** 예약 가능한 상품을 조회하거나 예약을 실행하는 도구가 응답 목록에 없다. 그래서 예약할 수 있는 것이 무엇인지 이 서버로는 답할 수 없다.

이 서버가 실제로 주는 것은 다음과 같다.

- **판매 리스팅(mkt_search_listings)**: 지금 조회 결과는 0건이다. 기준일이 없어 최신 상태로 단정할 수 없다. 연락처는 응답에 없다.
- **구매 요청(RFQ, mkt_search_rfqs)**: 지금 조회 결과는 0건이다. 기준일이 없다.
- **참여 역할(onboard_roles)**: 구매 사업장, 산지 농가, 물류 파트너, 개발자·AI 에이전트 4개 역할이 모두 OPEN 상태다. 가입 안내이지 예약 기능이 아니다.

### 근거로 쓴 응답 발췌

```
{"items":[],"_provenance":{"as_of":null,"as_of_field":null,"age_days":null,"stale":false,"source":null,"kind":"observed_or_model","served_at":"2026-12-01T05:11:50+00:00","note":"참고용 정보입니다. 사고팔지는 사람이 정합니다. 기준일이 오래됐거나 없으면 최신 값으로 말하지 마세요.","warnings":["기준일 없음 — 최신으로 단정하지 말 것"]}}
```

```
{"rfqs":[],"count":0,"farm_approved":null,"_provenance":{"as_of":null,"as_of_field":null,"age_days":null,"stale":false,"source":null,"kind":"observed_or_model","served_at":"2026-12-01T05:11:59+00:00","note":"참고용 정보입니다. 사고팔지는 사람이 정합니다. 기준일이 오래됐거나 없으면 최신 값으로 말하지 마세요.","warnings":["기준일 없음 — 최신으로 단정하지 말 것"]}}
```

```
{"roles":[{"code":"BUYER","status":"OPEN","label":"구매 사업장","one_liner":"식당·카페·마트·반찬가게·급식 — 농산물을 상시 구매하는 곳"},{"code":"FARM","status":"OPEN","label":"산지 농가","one_liner":"직접 재배해 출하하는 생산자·작목반·APC"},{"code":"LOGISTICS","status":"OPEN","label":"물류 파트너"},{"code":"DEVELOPER","status":"OPEN","label":"개발자 · AI 에이전트"}]
```

---

---

# 3회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | market_ticker | `{}` | 품목별 가격(원/kg)·전일 대비 % 12건 반환, 기준일 2026-12-01 잠정 집계, 박거래 2건 제외, rc=0 |
| 2 | mkt_search_listings | `{}` | 공개 매물 0건(기준일 없음 경고), rc=0 |

### 답변

이 서버는 **상품별 판매량(많이 팔린 순위)을 주지 않는다.** 조회한 도구는 가격과 등락만 준다.

- 오늘(2026-12-01) 경매 진행 중 잠정 집계에서 가격이 가장 많이 오른 품목은 멜론(+13.1%, 3,704.9원/kg)·당근(+12.7%, 1,289.3원/kg)·수박(+6.8%, 1,645.6원/kg)이다.
- 가장 많이 내린 품목은 파프리카(-15.6%, 1,778.6원/kg)·딸기(-13.0%, 17,145.1원/kg)·깻잎(-11.7%, 7,714.6원/kg)이다.
- 이 값은 오후 경매가 빠진 잠정치라 바뀔 수 있다. 전일(2026-11-30) 대비다.
- 거래가 얇은 품목 2종(거래 50건 또는 1,000kg 미만)은 등락률 노이즈라 제외됐다.
- 매물 검색(mkt_search_listings)은 기준일 없는 빈 목록을 돌려줘서 거래 활발도 근거로 쓸 수 없다.

따라서 "많이 팔린다"는 답은 이 서버 데이터로는 못 한다. 가격이 많이 움직인 품목을 말할 수 있을 뿐이다. 판매량 순위는 이 서버가 담지 않는다.

### 근거로 쓴 응답 발췌

```
{"as_of":"2026-12-01T05:14:17+00:00","basis_date":"2026-12-01","compare_date":"2026-11-30","unit":"원/kg","currency":"KRW","provisional":true,"collected_at":"2026-12-01T12:35:34","floor":{"min_trades":50,"min_qty_kg":1000.0,"excluded_thin":2},"items":[{"item":"파프리카","price_krw_kg":1778.6,"change_pct":-15.6},{"item":"멜론","price_krw_kg":3704.9,"change_pct":13.1},{"item":"딸기","price_krw_kg":17145.1,"change_pct":-13.0},{"item":"당근","price_krw_kg":1289.3,"change_pct":12.7},{"item":"깻잎","price_krw_kg":7714.6,"change_pct":-11.7},{"item":"감귤","price_krw_kg":1978.0,"change_pct":-10.5},{"item":"배추얼갈이","price_krw_kg":1405.2,"change_pct":-9.6},{"item":"풋고추","price_krw_kg":4145.2,"change_pct":-7.9},{"item":"시금치","price_krw_kg":3905.5,"change_pct":-7.4},{"item":"브로콜리","price_krw_kg":2497.8,"change_pct":-7.4},{"item":"상추","price_krw_kg":4567.7,"change_pct":-6.9},{"item":"수박","price_krw_kg":1645.6,"change_pct":6.8}],"note":"2026-12-01 경매 진행 중 잠정 집계입니다 — 오후 경매 미포함, 값이 바뀔 수 있습니다."
{"items":[],"_provenance":{"as_of":null,"as_of_field":null,"age_days":null,"stale":false,"source":null,"kind":"observed_or_model","served_at":"2026-12-01T05:14:22+00:00","warnings":["기준일 없음 — 최신으로 단정하지 말 것"]}}
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | mkt_search_rfqs | `{}` | 공개 구매 요청(RFQ) 0건, rc=0 |
| 2 | onboard_roles | `{}` | 참여 역할 4종 반환(구매 사업장·산지 농가·물류 파트너·개발자), rc=0 |

### 답변

이 서버 도구로는 **예약할 수 있는 상품·서비스 목록을 확인할 수 없다.** 예약·예매를 다루는 도구가 없다.

이 서버가 주는 것은 다음과 같다.

- 구매 요청(RFQ) 목록: 조회 시점 공개 요청이 0건이었다.
- 참여 역할 4종: 구매 사업장(식당·카페·마트 등), 산지 농가, 물류 파트너(운송사), 개발자·AI 에이전트. 네 역할 모두 상태가 OPEN이다.
- 역할 가입은 웹에서 한다. 설치는 필요 없다고 적혀 있다.

예약 가능 여부, 구체적 예약 상품, 요금은 이 서버에 없어서 답할 수 없다. 운송 요청과 견적은 물류 파트너 역할 안내에 나오지만, 이것을 예약이라고 말할 근거는 도구 출력에 없다.

### 근거로 쓴 응답 발췌

```
{"rfqs":[],"count":0,"farm_approved":null,"_provenance":{"as_of":null,"as_of_field":null,"age_days":null,"stale":false,"source":null,"kind":"observed_or_model","served_at":"2026-12-01T05:14:28+00:00","note":"참고용 정보입니다. 사고팔지는 사람이 정합니다. 기준일이 오래됐거나 없으면 최신 값으로 말하지 마세요.","warnings":["기준일 없음 — 최신으로 단정하지 말 것"]}}
{"roles":[{"code":"BUYER","status":"OPEN","label":"구매 사업장","one_liner":"식당·카페·마트·반찬가게·급식 — 농산물을 상시 구매하는 곳"},{"code":"FARM","status":"OPEN","label":"산지 농가","one_liner":"직접 재배해 출하하는 생산자·작목반·APC"},{"code":"LOGISTICS","status":"OPEN","label":"물류 파트너","one_liner":"차량·운송사가 직접 등록해 운송 요청을 받습니다. 우리는 차를 갖지 않습니다 — 연결만 합니다"},{"code":"DEVELOPER","status":"OPEN","label":"개발자 · AI 에이전트"}],"note":"설치가 필요 없습니다 — 웹에서 바로 씁니다."
```
