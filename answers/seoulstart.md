# com.seoulstart/seoulstart

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://seoulstart.com/api/mcp`.


---

# 1회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | housing_trend | `{"area":"강남구"}` | 2025-10~2026-09 월별 강남구 아파트 중위 월세·보증금·전세(국토교통부 신고 계약), rc=0 |
| 2 | housing_median | `{"area":"강남구"}` | 2026-09 강남구 아파트 중위 월세 ₩1,150,000 · 보증금 ₩200,000,000 (731건), rc=0 |
| 3 | housing_report | `{}` | 전국·서울 요약. 서울 아파트 매매 중위 ₩850,000,000, rc=0 |

### 답변

강남구 **매매** 실거래 시세는 이 서버가 주지 않습니다. 이 서버에 있는 강남구 수치는 **월세와 전세**뿐입니다.

- **서울 아파트 매매 중위가: ₩850,000,000** (2026-09 계약 기준, 서울 전체 값이며 강남구만 따로 떼어 준 것이 아닙니다)
- **강남구 아파트 전세 중위가: 2026-08 ₩945,000,000 → 2026-09 ₩840,000,000** (계약 건수 598건 → 533건). 한 달 사이 약 1억 500만 원 내려간 것으로 나오지만, 월별 계약 수가 적고 흔들림이 커서 하락 추세라고 단정하기는 어렵습니다.
- **강남구 아파트 월세 중위가: 2026-09 ₩1,150,000 (보증금 ₩200,000,000, 731건).** 최근 12개월 동안 월세 중위가 ₩820,000(2026-06)에서 ₩1,780,000(2026-01) 사이를 오르내려, 월 단위 값만으로는 방향을 읽기 어렵습니다.

요약하면, 이 서버 자료로는 "강남구 매매가가 요즘 어떻다"는 답을 할 수 없습니다. 매매 쪽은 서울 전체 중위값까지만 확인됩니다. 강남구 매매 실거래 추이가 필요하면 다른 출처를 보셔야 합니다.

※ 수치의 출처는 모두 국토교통부 실거래가 신고 계약 기준입니다. 응답 하단에 "계약이 너무 적은 달은 n/a"라는 안내가 있으나, 이번 응답의 2025-10~2026-09 행에는 n/a인 달이 없었습니다.

### 근거로 쓴 응답 발췌

```
Median apartment rent and jeonse in Gangnam-gu, Seoul, by month:

2026-07: rent ₩1,600,000 (deposit ₩297,000,000, 775 contracts), jeonse ₩900,000,000 (664 contracts)
2026-08: rent ₩1,600,000 (deposit ₩300,000,000, 605 contracts), jeonse ₩945,000,000 (598 contracts)
2026-09: rent ₩1,150,000 (deposit ₩200,000,000, 731 contracts), jeonse ₩840,000,000 (533 contracts)

n/a: too few contracts that month. Source: Reported contracts from the Ministry of Land, Infrastructure and Transport (국토교통부) real transaction price system. https://seoulstart.com/housing/rent/gangnam-gu?utm_source=mcp
```

```
Median monthly rent (월세) for apartments in Gangnam-gu, Seoul: ₩1,150,000 a month with a ₩200,000,000 deposit (Contracts signed in 2026-09, 731 contracts, median size 59.9 m²). Source: Reported contracts from the Ministry of Land, Infrastructure and Transport (국토교통부) real transaction price system. https://seoulstart.com/housing/rent/gangnam-gu?utm_source=mcp
```

```
Median reported housing prices, contracts signed in 2026-09.

Seoul:
  apartments: rent ₩700,000 (deposit ₩122,300,000), jeonse ₩588,000,000
  apartment sales: ₩850,000,000

Source: Reported contracts from the Ministry of Land, Infrastructure and Transport (국토교통부) real transaction price system. Full report: https://seoulstart.com/housing/report?utm_source=mcp
```

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

호출한 도구 없음. 이 서버의 도구 목록(list 조회 결과)에 법원경매·공매 물건, 감정가, 유찰 횟수를 다루는 도구가 없습니다. 목록에 있는 것은 구인 검색(search_jobs · jobs_overview · visa_sponsoring_companies)과 임대·매매 시세 도구(housing_median · housing_trend · housing_compare · housing_report)뿐이어서, 경매 질문에 쓸 수 있는 도구가 이 서버에는 없다고 판단해 부르지 않았습니다.

### 답변

이 서버로는 지금 경매 나온 서울 아파트나 유찰 횟수를 확인할 수 없습니다. 이 서버는 경매 데이터를 주지 않습니다. 지금 이 서버에서 확인할 수 있는 것은 서울 아파트 매매 중위가(₩850,000,000, 2026-09 계약 기준)까지이고, 경매 물건별 유찰 여부는 이 서버 범위 밖입니다. 경매 물건과 유찰 횟수는 이 서버가 아닌 다른 출처에서 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
search_jobs	필수=-	Search open jobs for foreigners on Seoulstart: jobs in South Korea that hire people on foreign visas, remote jobs, global jobs (including Japan) and A
jobs_overview	필수=-	Counts of the open jobs on Seoulstart Jobs: how many jobs in South Korea for foreigners, remote, global (including Japan) and AI training jobs, with t
visa_sponsoring_companies	필수=-	Employers in South Korea with open jobs on Seoulstart that mention visa sponsorship or are professional roles that usually hire on the E-7 visa, ranke
housing_median	필수=area	Median monthly rent and deposit, jeonse deposit, or apartment sale price in an area of South Korea, from reported contracts (MOLIT). Fits questions ab
housing_trend	필수=area	Month by month median apartment rent, deposit and jeonse deposit in an area of South Korea for each of the most recent months (up to 12), from reporte
housing_compare	필수=area_a,area_b	Median monthly rent, jeonse deposit and apartment sale price side by side for two areas of South Korea, from reported contracts (MOLIT). Fits choosing
housing_report	필수=-	The nationwide and Seoul summary of reported housing contracts (MOLIT): median monthly rent, jeonse deposit and apartment sale price by home type, how
```

---

---

# 2회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 | 
|---|---|---|---|
| 1 | housing_median | `{"area":"서울 강남구"}` | 지역명 인식 실패(서버가 "Mapo-gu" 같은 영문 구명을 요구), rc=1 |
| 2 | housing_trend | `{"area":"서울 강남구"}` | 같은 지역명 인식 실패, rc=1 |
| 3 | housing_report | `{}` | 전국·서울 요약(2026-09 계약 기준), rc=0 |
| 4 | housing_median | `{"area":"Gangnam-gu"}` | 강남구 아파트 월세 중앙값 응답(2026-09 계약 731건), rc=0 |

### 답변

강남구 아파트 실거래가는 이 서버에서 **일부만** 답할 수 있다. 기준은 2026-09 계약이다.

- 강남구 아파트 월세 중앙값: 월 1,150,000원, 보증금 200,000,000원 (계약 731건, 중앙 면적 59.9㎡)
- 강남구 아파트 매매가·전세가 중앙값은 이 호출에서 받지 못했다. 강남구 월별 추이(housing_trend)도 지역명 인식 실패로 받지 못했다.
- 참고로 서울 전체 아파트 중앙값(2026-09): 매매 850,000,000원, 전세 보증금 588,000,000원, 월세 700,000원(보증금 122,300,000원)이다. 이 수치는 강남구가 아니라 서울 전체다.

"요즘 어떤지"(추세)는 이 서버에서 확인되지 않았다. 최신 데이터가 2026-09 계약분이라는 점도 함께 봐 달라.

※ 이 서버 응답은 국토교통부 실거래 신고 자료 기준이다.

### 근거로 쓴 응답 발췌

```
No area called "서울 강남구" in the Seoulstart housing data. Try a district such as "Mapo-gu", a city such as "Suwon-si", or a province such as "Gyeonggi".
Median monthly rent (월세) for apartments in Gangnam-gu, Seoul: ₩1,150,000 a month with a ₩200,000,000 deposit (Contracts signed in 2026-09, 731 contracts, median size 59.9 m²). Source: Reported contracts from the Ministry of Land, Infrastructure and Transport (국토교통부) real transaction price system. https://seoulstart.com/housing/rent/gangnam-gu?utm_source=mcp
Median reported housing prices, contracts signed in 2026-09.

South Korea:
  apartments: rent ₩500,000 (deposit ₩40,000,000), jeonse ₩300,000,000
  officetels: rent ₩580,000 (deposit ₩10,000,000), jeonse ₩197,000,000
  villas (multi-family houses): rent ₩450,000 (deposit ₩20,000,000), jeonse ₩187,000,000
  apartment sales: ₩373,875,000

Seoul:
  apartments: rent ₩700,000 (deposit ₩122,300,000), jeonse ₩588,000,000
  officetels: rent ₩680,000 (deposit ₩20,000,000), jeonse ₩240,000,000
  villas (multi-family houses): rent ₩490,000 (deposit ₩60,000,000), jeonse ₩230,000,000
  apartment sales: ₩850,000,000

Source: Reported contracts from the Ministry of Land, Infrastructure and Transport (국토교통부) real transaction price system. Full report: https://seoulstart.com/housing/report?utm_source=mcp
```

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| — | (해당 도구 없음) | — | 목록 조회 결과 경매 관련 도구가 없음 (목록 조회 rc=0, 호출 대상 없음) |

### 답변

이 서버에는 경매 물건이나 유찰 횟수를 주는 도구가 없어서 **답할 수 없다**. 서버 도구 목록은 구인(search_jobs·jobs_overview·visa_sponsoring_companies)과 주거 시세(housing_median·housing_trend·housing_compare·housing_report) 7종뿐이다. 경매 목록·유찰 횟수·최저가는 이 서버 데이터에 없다.

서울 아파트 경매 유찰 정보가 필요하면 이 서버 밖의 경매 데이터 출처를 따로 찾아야 한다. 이 서버 응답으로 유찰 여부를 추측하지는 않았다.

### 근거로 쓴 응답 발췌

```
search_jobs	필수=-	Search open jobs for foreigners on Seoulstart: jobs in South Korea that hire people on foreign visas, remote jobs, global jobs (including Japan) and A
jobs_overview	필수=-	Counts of the open jobs on Seoulstart Jobs: how many jobs in South Korea for foreigners, remote, global (including Japan) and AI training jobs, with t
visa_sponsoring_companies	필수=-	Employers in South Korea with open jobs on Seoulstart that mention visa sponsorship or are professional roles that usually hire on the E-7 visa, ranke
housing_median	필수=area	Median monthly rent and deposit, jeonse deposit, or apartment sale price in an area of South Korea, from reported contracts (MOLIT). Fits questions ab
housing_trend	필수=area	Month by month median apartment rent, deposit and jeonse deposit in an area of South Korea for each of the most recent months (up to 12), from reporte
housing_compare	필수=area_a,area_b	Median monthly rent, jeonse deposit and apartment sale price side by side for two areas of South Korea, from reported contracts (MOLIT). Fits choosing
housing_report	필수=-	The nationwide and Seoul summary of reported housing contracts (MOLIT): median monthly rent, jeonse deposit and apartment sale price by home type, how
```

---

---

# 3회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | housing_trend | `{"area":"강남구"}` | 강남구 아파트 월별 월세·보증금·전세 중위값 2025-10~2026-09 (12개월), rc=0 |
| 2 | housing_median | `{"area":"강남구"}` | 2026-09 강남구 아파트 월세 중위 115만원·보증금 2억 (731건), rc=0 |
| 3 | housing_report | `{}` | 2026-09 전국·서울 요약(아파트 매매 중위 포함), 강남구 단위 매매값은 없음, rc=0 |

### 답변

강남구 아파트의 2026년 9월 기준 중위값은 **월세 115만 원·보증금 2억 원(계약 731건), 전세 8억 4천만 원(계약 533건)**입니다. 기준은 국토교통부 신고 실거래 계약이고, 신고 계약 기준 값입니다.

- **전세**: 2025년 10월 9억 원 → 2026년 8월 9억 4,500만 원 → 2026년 9월 8억 4,000만 원. 8월 고점에서 한 달 사이 내려왔습니다. 월 계약 수가 2025년 말 1,300~1,450건에서 2026년 9월 533건으로 줄어 표본이 얇아진 점도 함께 봐 주세요.
- **월세**: 달마다 크게 튑니다. 2026년 6월 82만 원, 3월 110만 원, 2026년 1월 178만 원처럼 같은 강남구라도 달마다 값이 흔들려 추세로 읽기 어렵습니다. 월 계약 수가 600~1,400건인데도 이렇게 흔들려서, 월세 한 달 값을 시세로 믿지 않는 편이 안전합니다.
- **매매(실거래가)**: 이 서버는 강남구 단위 아파트 매매 중위값을 주지 않습니다. 확인된 값은 **서울 전체 아파트 매매 중위 8억 5,000만 원**(2026년 9월)뿐입니다. 강남구 매매 가격 추이는 이 서버 답으로는 드릴 수 없습니다.

요약하면, 강남구 전세 시세는 2026년 8월 고점 이후 9월에 내려왔고, 월세는 표본 흔들림이 커서 판단 근거로 약합니다. 매매 실거래가는 이 서버에 강남구 단위 값이 없습니다.

출처: 국토교통부 실거래가 신고 계약 (https://seoulstart.com/housing/rent/gangnam-gu?utm_source=mcp)

### 근거로 쓴 응답 발췌

```
Median apartment rent and jeonse in Gangnam-gu, Seoul, by month:

2025-10: rent ₩1,600,000 (deposit ₩300,000,000, 1076 contracts), jeonse ₩900,000,000 (997 contracts)
2026-01: rent ₩1,780,000 (deposit ₩315,000,000, 1078 contracts), jeonse ₩850,000,000 (1238 contracts)
2026-03: rent ₩1,100,000 (deposit ₩241,400,000, 1245 contracts), jeonse ₩850,000,000 (847 contracts)
2026-06: rent ₩820,000 (deposit ₩172,650,000, 1356 contracts), jeonse ₩890,000,000 (757 contracts)
2026-08: rent ₩1,600,000 (deposit ₩300,000,000, 605 contracts), jeonse ₩945,000,000 (598 contracts)
2026-09: rent ₩1,150,000 (deposit ₩200,000,000, 731 contracts), jeonse ₩840,000,000 (533 contracts)

n/a: too few contracts that month. Source: Reported contracts from the Ministry of Land, Infrastructure and Transport (국토교통부) real transaction price system. https://seoulstart.com/housing/rent/gangnam-gu?utm_source=mcp
```

```
Median monthly rent (월세) for apartments in Gangnam-gu, Seoul: ₩1,150,000 a month with a ₩200,000,000 deposit (Contracts signed in 2026-09, 731 contracts, median size 59.9 m²). Source: Reported contracts from the Ministry of Land, Infrastructure and Transport (국토교통부) real transaction price system. https://seoulstart.com/housing/rent/gangnam-gu?utm_source=mcp
```

```
Median reported housing prices, contracts signed in 2026-09.

Seoul:
  apartments: rent ₩700,000 (deposit ₩122,300,000), jeonse ₩588,000,000
  apartment sales: ₩850,000,000
```

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| — | (없음) | — | 호출하지 않음. 이 서버 도구 목록(list)에 경매·유찰 관련 도구가 없음 |

### 답변

이 서버는 경매 물건과 유찰 횟수를 제공하지 않습니다. 도구는 구인(외국인 대상 채용)·주거 실거래 중위값(월세·전세·매매)·지역 비교 도구뿐이라, 지금 경매에 나온 서울 아파트 목록이나 유찰 횟수는 이 서버로는 확인할 수 없습니다. 경매 물건과 유찰 정보는 경매 정보를 직접 제공하는 다른 곳에서 확인해 주셔야 합니다.

참고로 이 서버에서 서울 아파트 매매 중위값은 8억 5,000만 원(2026년 9월)입니다. 이 값은 실거래 중위이고 경매 낙찰가나 유찰가가 아니므로, 경매 판단 근거로 쓰시면 안 됩니다.

### 근거로 쓴 응답 발췌

```
(해당 없음 — 이 서버에 경매·유찰 도구가 없어 호출하지 않았다.)
```

---
