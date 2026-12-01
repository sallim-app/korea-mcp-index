# com.koreapropertydata/korea-real-estate

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://api.koreapropertydata.com/mcp`.


---

# 1회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_regions | `{"query":"강남구"}` | 강남구 지역코드 11680 확인, rc=0 |
| 2 | monthly_stats | `{"region":"11680","property_type":"APT"}` | 실패: tier_limit(BUSINESS 플랜 전용, 현재 basic), rc=1 |
| 3 | search_sales | `{"region":"11680","property_type":"APT"}` | 최신순 실거래 목록 출력이 30000바이트를 넘어 잘림 여부 불명확(원 출력 29.3KB), rc=0 |
| 4 | search_sales | `{"region":"11680","property_type":"APT","limit":10}` | 최신 10건 수신(2026-11-18~11-27), has_more=true, rc=0 |

### 답변

강남구 아파트 실거래의 **추세(상승·하락)는 이 서버로는 답할 수 없습니다.** 월별 중위가·㎡당 가격을 주는 집계 도구(monthly_stats)는 BUSINESS 플랜 전용이라 지금 연결된 basic 등급에서는 막혀 있습니다.

대신 이 서버가 준 것은 **최근 실거래 10건**(2026-11-18 ~ 11-27 신고분)입니다. 10건으로는 시세 방향을 말할 수 없으니, 개별 거래로만 보시면 됩니다.

- 은마 84.43㎡ · 5층 · 340,000만 원 (2026-11-20, 중개) → ㎡당 40,270,046원
- 역삼I'PARK 28.25㎡ · 5층 · 108,000만 원 (2026-11-18, 중개) → ㎡당 38,230,088원
- 강남 더샵 포레스트 124.58㎡ · 11층 · 342,000만 원 (2026-11-25, 중개) → ㎡당 27,452,240원
- 세곡푸르지오 84.83㎡ · 11층 · 208,000만 원 (2026-11-21, 중개) → ㎡당 24,519,627원
- 대우디오빌 30.03㎡ · 15층 · 30,000만 원 (2026-11-19, 중개, 당일 등록) → ㎡당 9,990,010원

(가격은 도구가 준 원값 원(KRW)을 만 원 단위로 옮긴 것입니다. 같은 구 안에서도 단지·면적에 따라 ㎡당 가격 차이가 크고, 이 목록만으로는 평균이나 방향을 판단할 수 없습니다.)

데이터 신선도: 강남구 APT 수집 범위는 2006-01 ~ 2026-12, 마지막 갱신 2026-12-01 03:01 (+09:00)입니다.

### 근거로 쓴 응답 발췌

```
Error executing tool monthly_stats: tier_limit: Monthly statistics are part of the BUSINESS plan. {"tier": "basic"}
      "name_ko": "은마",
      "area_m2": 84.43,
      "floor": 5,
      "deal_date": "2026-11-20",
      "price_krw": 3400000000,
      "price_per_m2_krw": 40270046,
      "name_ko": "역삼I'PARK",
      "area_m2": 28.25,
      "deal_date": "2026-11-18",
      "price_krw": 1080000000,
      "price_per_m2_krw": 38230088,
      "name_ko": "강남 더샵 포레스트",
      "area_m2": 124.58,
      "deal_date": "2026-11-25",
      "price_krw": 3420000000,
      "price_per_m2_krw": 27452240,
      "name_ko": "세곡푸르지오",
      "area_m2": 84.83,
      "deal_date": "2026-11-21",
      "price_krw": 2080000000,
      "price_per_m2_krw": 24519627,
      "name_ko": "대우디오빌",
      "area_m2": 30.03,
      "deal_date": "2026-11-19",
      "price_krw": 300000000,
      "price_per_m2_krw": 9990010,
      "sort": "deal_date_desc",
      "tier": "basic",
      "has_more": true,
      "earliest_month": "2006-01",
      "latest_month": "2026-12",
      "last_refreshed_at": "2026-12-01T03:01:53+09:00",
```

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| — | (호출 없음) | — | 이 서버 도구 목록(search_regions · search_sales · search_rentals · complex_summary · monthly_stats · coverage)에 경매·유찰 도구가 없어 호출하지 않음 |

### 답변

이 서버로는 **답할 수 없습니다.** 제가 쓸 수 있는 도구에는 경매 물건이나 유찰 횟수를 주는 것이 없습니다. 이 서버가 주는 것은 아파트·연립 등의 **실거래 신고 내역과 지역 집계**(그중 월별 집계는 상위 플랜 전용)뿐입니다.

그래서 어느 물건이 몇 번 유찰됐는지, 지금 나온 경매 목록이 무엇인지는 확인하지 못했습니다. 지어내지 않았습니다. 경매 현황은 경매 정보를 직접 다루는 다른 출처로 확인하셔야 합니다.

---

---

# 2회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | search_regions | `{"query":"강남구"}` | 강남구 코드 11680 확인 (region_code 11680, 서울특별시 강남구), rc=0 |
| 2 | monthly_stats | `{"region":"11680","property_type":"APT"}` | 등급 제한으로 거절 (tier_limit: BUSINESS plan, tier=basic), rc=1 |
| 3 | monthly_stats | `{"region":"11680","property_type":"APT","rent_type":"MONTHLY"}` | 같은 등급 제한 거절 (tier=basic), rc=1 |
| 4 | search_sales | `{"region":"11680","property_type":"APT"}` | 최신 순 거래 목록 응답 (결과가 29.3KB라 화면에는 첫 레코드 일부만 보임), rc=0 |

### 답변

강남구 아파트 실거래 **시세 추이는 이 서버로 지금 답할 수 없습니다.**

- 월별 집계(중앙값·평균·분위 가격, ㎡당 가격)는 이 서버에서 BUSINESS 요금제 기능이라, 현재 이용 등급(basic)으로는 거절됐습니다. 매매·전월세 모두 같은 이유로 거절됐습니다.
- 대신 최신 거래 목록(search_sales)은 받았습니다. 다만 응답이 약 29KB라 제가 화면에서 본 것은 첫 거래 1건뿐입니다. 그 한 건으로 "요즘 시세가 오르는지 내리는지"를 판단할 수는 없습니다.
- 확인된 최신 거래 1건: 2026-11-27, 역삼동 EGSoulLeader, 전용 19.37㎡, 2층, 175,000,000원, ㎡당 9,034,590원, 중개거래. 이 한 건은 추세가 아니라 개별 거래 사례입니다.
- 이 서버가 담는 데이터 기준일은 2026-12 거래월까지입니다(coverage: 아파트 매매 latest_deal_month 2026-12).

원하시면 같은 서버의 요금제 상향 없이 볼 수 있는 범위(개별 거래 목록을 기간·면적별로 나눠 직접 집계)를 안내할 수 있습니다. 그 집계는 제가 목록을 전부 읽어야 해서 이번 회차에서는 하지 않았습니다.

### 근거로 쓴 응답 발췌

```
{
  "data": [
    {
      "property_type": "APT",
      "region": {"sgg_cd": "11680", "name_ko": "강남구", "dong_ko": "역삼동"},
      "complex": {"name_ko": "EGSoulLeader"},
      "area_m2": 19.37,
      "floor": 2,
      "deal_date": "2026-11-27",
      "price_krw": 175000000,
      "price_per_m2_krw": 9034590,
      "is_cancelled": false,
      "dealing_type_label": "Via licensed broker"
    },
Error executing tool monthly_stats: tier_limit: Monthly statistics are part of the BUSINESS plan. {"tier": "basic"}
```

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | coverage | `{}` | 데이터 원천 12종 전부 국토교통부 실거래(RTMS) 매매·전월세, 경매 원천 없음, rc=0 |

### 답변

**이 서버로는 경매 물건과 유찰 횟수를 확인할 수 없습니다.** 이 서버는 국토교통부 실거래 데이터(매매·전월세)만 담고 있고, 법원경매·공매 데이터와 유찰 정보는 없습니다. 실제로 coverage 응답의 원천 목록에도 경매 관련 항목이 없습니다. 그래서 "유찰 많이 된 물건"을 지어내지 않았습니다.

경매 물건은 다른 경로에서 확인해야 합니다(예: 법원경매정보 사이트, 온비드 공매). 이 서버 기준으로는 **서울 아파트 실거래 자료만** 확인할 수 있다는 점만 알려드립니다.

### 근거로 쓴 응답 발췌

```
{
  "sources": [
    {"source": "RTMSDataSvcAptTradeDev", "property_type": "APT", "kind": "sale", "latest_deal_month": "2026-12", "rows_total": 11479801},
    {"source": "RTMSDataSvcAptRent", "property_type": "APT", "kind": "rent", "latest_deal_month": "2026-12", "rows_total": 13513747},
    {"source": "RTMSDataSvcOffiTrade", "property_type": "OFFI", "kind": "sale", "latest_deal_month": "2026-12", "rows_total": 756093}
  ],
  "source": "MOLIT RTMS via data.go.kr, KOGL Type 1"
}
```

---

---

# 3회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 | 
|---|---|---|---|
| 1 | search_regions | `{"query":"강남구"}` | 강남구 코드 11680 확인 (region_code 11680), rc=0 |
| 2 | monthly_stats | `{"region":"11680","property_type":"APT"}` | tier_limit 거절: "Monthly statistics are part of the BUSINESS plan" (tier basic), rc=1 |
| 3 | search_sales | `{"region":"11680","property_type":"APT"}` | 최근 거래 목록(최신순) 응답 원문 약 29.3KB. 앞 약 15KB만 읽음 — 9건 확인(11-19~11-27 거래), rc=0 |

### 답변

강남구 아파트 실거래 **추세(중앙값·평균·월별 변화)는 이 서버로 답할 수 없습니다.** 월별 집계 도구(monthly_stats)가 유료 요금제(BUSINESS) 전용이라 현재 조회 권한으로는 거절됩니다. 그래서 "요즘 어때"를 수치로 판단할 근거가 없습니다.

대신 최신순 실거래 목록에서 확인한 것(2026-11-19 ~ 11-27 거래, 9건, 기준: 국토교통부 실거래 신고분):

- 강남 더샵 포레스트 (수서동) 124.58㎡ · 11층 · 34억 2,000만원 (11-25)
- 은마 (대치동) 84.43㎡ · 5층 · 34억원 (11-20) · 3.4억 ÷ 84.43㎡ 기준 ㎡당 약 4,027만원
- 라디안 (논현동) 113.04㎡ · 2층 · 16억 2,500만원 (11-21)
- 쌍용 (논현동) 84.87㎡ · 2층 · 14억 9,500만원 (11-21)
- 세곡푸르지오 (세곡동) 84.83㎡ · 11층 · 20억 8,000만원 (11-21)
- 시티프라디움더강남201동 (역삼동) 70.54㎡ · 17층 · 14억 9,500만원 (11-23)
- 대우아이빌명문가 (대치동) 34.2㎡ · 9층 · 2억 8,000만원 (11-24, 직거래)
- 대우디오빌 (역삼동) 30.03㎡ · 15층 · 3억원 (11-19)
- EGSoulLeader (역삼동) 19.37㎡ · 2층 · 1억 7,500만원 (11-27)

이 9건은 표본이 작고 전체 거래의 일부라서 "올랐다/내렸다"를 말할 수 없습니다. 같은 84㎡대라도 은마(1979년 준공, 34억)와 세곡푸르지오(2012년 준공, 20.8억)처럼 단지·층·연식 차이가 커서 한 줄로 시세라고 묶기 어렵습니다. 추세가 필요하면 운영자 쪽 유료 요금제(BUSINESS)가 있어야 monthly_stats를 쓸 수 있습니다.

※ 도구 응답은 MOLIT 실거래 원자료이며 가공하지 않았습니다. 출처: 국토교통부 (data.go.kr, 공공누리 제1유형).

### 근거로 쓴 응답 발췌

```
Error executing tool monthly_stats: tier_limit: Monthly statistics are part of the BUSINESS plan. {"tier": "basic"}
```
```
  "data": [
      "property_type": "APT",
      "region": {
        "sgg_cd": "11680",
        "name": "Gangnam-gu",
        "name_ko": "강남구",
        "dong": "Suseo-dong",
      "complex": {
        "name_ko": "강남 더샵 포레스트",
      "area_m2": 124.58,
      "floor": 11,
      "deal_date": "2026-11-25",
      "price_krw": 3420000000,
      "name_ko": "대우아이빌명문가(891-23)",
      "area_m2": 34.2,
      "floor": 9,
      "deal_date": "2026-11-24",
      "price_krw": 280000000,
      "dealing_type_label": "Direct (no broker)",
      "name_ko": "은마",
      "area_m2": 84.43,
      "floor": 5,
      "build_year": 1979,
      "deal_date": "2026-11-20",
      "price_krw": 3400000000,
      "name_ko": "세곡푸르지오",
      "area_m2": 84.83,
      "deal_date": "2026-11-21",
      "price_krw": 2080000000,
      "name_ko": "쌍용",
      "area_m2": 84.87,
      "deal_date": "2026-11-21",
      "price_krw": 1495000000,
      "name_ko": "라디안",
      "area_m2": 113.04,
      "deal_date": "2026-11-21",
      "price_krw": 1625000000,
      "name_ko": "시티프라디움더강남201동",
      "area_m2": 70.54,
      "deal_date": "2026-11-23",
      "price_krw": 1495000000,
      "name_ko": "대우디오빌",
      "area_m2": 30.03,
      "deal_date": "2026-11-19",
      "price_krw": 300000000,
      "name_ko": "EGSoulLeader",
      "area_m2": 19.37,
      "deal_date": "2026-11-27",
      "price_krw": 175000000,
```
(출력 잘림 아님 — 원문 29.3KB 중 앞 15KB만 읽었다. 나머지 건은 확인하지 않았다.)

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | coverage | `{}` | 소스 12종 전부 국토부 실거래(매매·전월세·오피스텔·연립·단독·토지·공장 등) 신선도 목록. 경매·공매 소스 없음, rc=0 |

### 답변

이 서버로는 답할 수 없습니다. 이 서버에는 **경매 물건·유찰 회차 정보를 주는 도구가 없습니다.** 도구는 실거래 목록(search_sales·search_rentals), 월별 집계(monthly_stats, 유료), 단지 요약(complex_summary), 지역 코드 검색(search_regions), 수집 신선도(coverage) 7종이고, coverage가 알려주는 자료원도 전부 국토교통부 실거래 신고분입니다. 법원경매·공매 자료는 이 서버 범위 밖입니다. 지금 경매 중인 물건과 유찰 횟수는 대법원 경매정보나 온비드 등 경매 원천에서 직접 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
  "sources": [
    {
      "source": "RTMSDataSvcAptTradeDev",
      "property_type": "APT",
      "kind": "sale",
      "latest_deal_month": "2026-12",
      "last_refreshed_at": "2026-12-01T03:02:40+09:00",
      "rows_total": 11479801
    },
    {
      "source": "RTMSDataSvcAptRent",
      "property_type": "APT",
      "kind": "rent",
      "latest_deal_month": "2026-12",
      "rows_total": 13513747
    },
    (… 이하 RTMSDataSvcOffi·RH·SH·Land·Nrg·Silv·Indu 소스, 전부 MOLIT RTMS …)
  "source": "MOLIT RTMS via data.go.kr, KOGL Type 1",
```

---
