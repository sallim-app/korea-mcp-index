# io.github.hoftlab/kr-realestate-mcp

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://kr-realestate-mcp.gamto.workers.dev/mcp`.


---

# 1회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 | 
|---|---|---|---|
| 1 | kr_region_market | `{"region":"서울 강남구"}` | 1차 시도는 공공데이터포털 연결 타임아웃(`error: NETWORK`, retryable=true). 2차 재시도에 성공(시군구 시장 스냅샷, 2026-10~2026-12), rc=0 |

### 답변

서울 강남구 아파트 매매 실거래 기준으로, 조회된 기간은 **2026년 10월~12월**입니다. 11월은 신고가 아직 진행 중인 달이라 건수가 늘어나는 중이고, 12월은 집계된 거래가 0건입니다.

- **거래 240건**(취소 9건), 단지 115개. 전체 중위 거래가는 **269,250만원(약 26억 9천만원)**입니다.
- **평당 중위가는 12,820만원/평**입니다(서버 표기 그대로). 기간 전후반 평당가 변화율은 **-4.6%**입니다. 서버는 변화율을 11·12월을 뺀 기간(trendBasis)으로 계산했다고 밝혔습니다.
- **월별**: 10월 162건, 중위 291,000만원(평당 13,012만원). 11월 78건, 중위 199,750만원(평당 12,413만원, 신고 진행 중이라 불완전).
- **동별 편차가 큽니다**: 압구정동 23건 중위 645,000만원, 대치동 53건 중위 319,000만원, 역삼동 25건 중위 80,000만원. 역삼동 값은 표본 구성에 따라 크게 흔들릴 수 있는데, 서버는 그 이유를 설명하지 않았습니다.
- **단지**: 은마(대치동, 1979년) 29건 중위 319,000만원, 도곡렉슬(도곡동, 2006년) 11건 중위 293,000만원.
- **면적대별 중위**: 60㎡ 미만 149,250만원(80건), 60~85㎡ 310,000만원(103건), 85~135㎡ 349,000만원(34건), 135㎡ 초과 645,000만원(23건).

이 도구는 최근 3개월 스냅샷만 줍니다. 긴 기간의 추세는 이 도구로는 확인할 수 없습니다. 금액 단위는 만원, 면적은 전용면적(㎡)입니다.

### 근거로 쓴 응답 발췌

```
{"region":{"lawdCd":"11680","lawdCds":["11680"],"fullName":"서울특별시 강남구","umd":null},"period":{"from":"2026-10","to":"2026-12","yms":["202610","202611","202612"]},"unit":{"amount":"만원","pricePerPyeong":"만원/평"},"market":{"total":{"count":240,"cancelled":9,"complexes":115,"median":269250,"medianPerPyeong":12820,"perPyeongHalfChangePct":-4.6},"monthly":[{"ym":"2026-10","incomplete":false,"count":162,"cancelled":7,"directSharePct":1.2,"median":291000,"medianPerPyeong":13012},{"ym":"2026-11","incomplete":true,"count":78,"cancelled":2,"directSharePct":11.5,"median":199750,"medianPerPyeong":12413},{"ym":"2026-12","incomplete":true,"count":0,"cancelled":0,"directSharePct":null,"median":null,"medianPerPyeong":null}],"byUmd":[{"umd":"대치동","count":53,"median":319000,"medianPerPyeong":13312},{"umd":"개포동","count":33,"median":264500,"medianPerPyeong":14148},{"umd":"역삼동","count":25,"median":80000,"medianPerPyeong":4214},{"umd":"압구정동","count":23,"median":645000,"medianPerPyeong":16085},{"umd":"도곡동","count":22,"median":280500,"medianPerPyeong":12543},{"umd":"수서동","count":21,"median":195000,"medianPerPyeong":13023},{"umd":"삼성동","count":17,"median":313000,"medianPerPyeong":9409},{"umd":"자곡동","count":15,"median":175500,"medianPerPyeong":8441},{"umd":"논현동","count":15,"median":162500,"medianPerPyeong":9342},{"umd":"청담동","count":8,"median":252500,"medianPerPyeong":9415},{"umd":"일원동","count":3,"median":280000,"medianPerPyeong":10896},{"umd":"세곡동","count":3,"median":200000,"medianPerPyeong":8106},{"umd":"신사동","count":2,"median":235750,"medianPerPyeong":7771}],"areaMix":[{"band":"60~85㎡","count":103,"median":310000},{"band":"85~135㎡","count":34,"median":349000},{"band":"135㎡ 초과","count":23,"median":645000},{"band":"60㎡ 미만","count":80,"median":149250}],"topByCount":[{"aptName":"은마","umd":"대치동","buildYear":1979,"count":29,"median":319000,"medianPerPyeong":13561},{"aptName":"성원대치2단지아파트","umd":"개포동","buildYear":1992,"count":13,"median":147000,"medianPerPyeong":14148},{"aptName":"도곡렉슬","umd":"도곡동","buildYear":2006,"count":11,"median":293000,"medianPerPyeong":14331},…(중략)…],"topByPerPyeong":[…(중략)…]},
"note":"실거래 신고 기한(계약 후 30일) 때문에 이번 달·지난달(incomplete=true)은 건수가 아직 늘어나는 중이다. 기간 변화율은 이 두 달을 뺀 기간(trendBasis)으로 계산했다.","upstreamCalls":2}
```

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_pricing | `{}` | 도구 11종 목록과 데이터 출처 반환. 경매·공매·유찰 관련 도구는 없음, rc=0 |
| 2 | kr_subscription_search | `{"region":"서울"}` | 서울 청약 공고 4건(분양 공고, 경매 아님). 경매 물건 데이터 없음 확인, rc=0 |

### 답변

이 서버로는 답할 수 없습니다. 서버에는 법원경매나 공매 도구가 없어서 경매 물건과 유찰 횟수를 확인할 수 없습니다. 서버 도구는 아파트 매매·전월세 실거래, 단지 정보, 분양권·입주권 전매, 시군구 시장, 청약 공고·경쟁률뿐입니다. 청약 검색으로 서울 공고 4건(경희궁 에피트, 해링턴 플레이스 문래, 중화역 라온프라이빗 센트로, 고덕강일지구 3단지)을 확인했지만 이것은 분양 공고이며 경매 물건이 아닙니다. 그래서 "유찰이 많이 된 경매 물건"이 있는지는 이 서버로 판단할 수 없고, 경매 정보는 다른 출처에서 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
[kr_subscription_search 응답 발췌]
{"query":{"region":"서울","name":null,"announcedFrom":"2026-09-02","announcedTo":null,"upcomingOnly":false},"totalCount":4,"count":4,"notices":[{"houseManageNo":"2026000505","pblancNo":"2026000505","name":"경희궁 에피트","houseType":"APT","houseDetailType":"민영","rentType":"분양주택","region":"서울",…(중략)…"upstreamCalls":1}
[kr_pricing 응답 발췌]
{"service":"kr-realestate-mcp","payment":{"protocol":"x402 (MCP transport)","currency":"USDC","network":"eip155:84532","recipient":null,"freeMode":true,"note":"유료 도구는 결제 없이 호출하면 code 402 상당의 isError 응답(accepts에 결제 조건)을 돌려준다. isError 결과(지역/단지 모호, 상위 API 오류)는 정산되지 않는다."},"tools":[{"name":"kr_pricing","title":"요금·데이터 출처 안내","priceUSD":0,"summary":"도구 목록, 건당 가격, 결제 네트워크, 데이터 출처·갱신 주기, 면책","sources":[]},{"name":"kr_region_lookup","title":"지역명 → 법정동코드","priceUSD":0,"summary":"'분당', '서울 강남구', '역삼동' 같은 지역명을 실거래가 API용 시군구 코드(5자리)로 변환","sources":["행정안전부 법정동코드"]},{"name":"kr_apt_search","title":"단지 검색","priceUSD":0,"summary":"지역 + 단지명 키워드로 K-apt 등록 단지 후보(단지코드·법정동)를 찾는다. 유료 도구 호출 전 이름 확정용","sources":["국토교통부 공동주택 단지 목록"]},{"name":"kr_apt_trades","title":"단지 매매 실거래 목록","priceUSD":0.01,"summary":"단지명 + 기간(최대 24개월) → 정규화된 매매 거래 목록(면적·층·금액·평당가·해제·직거래 여부). 아파트 또는 오피스텔","sources":["국토교통부 아파트·오피스텔 매매 실거래가"]},{"name":"kr_apt_price_summary","title":"단지 매매 시세 요약","priceUSD":0.02,"summary":"면적타입별 건수·최저/최고/평균/중위·최근 거래·평당가, 월별 추이, 직전 기간 대비 변화율","sources":["국토교통부 아파트 매매 실거래가"]},{"name":"kr_apt_rents","title":"단지 전월세 실거래 목록","priceUSD":0.01,"summary":"단지명 + 기간 → 전세/월세 구분, 보증금·월세, 신규/갱신, 갱신요구권 사용 여부","sources":["국토교통부 아파트 전월세 실거래가"]},{"name":"kr_apt_rent_summary","title":"단지 전월세 요약 + 전세가율","priceUSD":0.02,"summary":"면적타입별 전세·월세 집계와 매매 중위가 대비 전세가율","sources":["국토교통부 아파트 매매·전월세 실거래가"]},{"name":"kr_apt_profile","title":"단지 기본정보","priceUSD":0.01,"summary":"세대수·동수·사용승인일·시공사·난방·복도형식·면적 구성·주차·승강기·지하철·편의시설","sources":["국토교통부 공동주택 기본/상세 정보"]},{"name":"kr_apt_report","title":"단지 종합 리포트","priceUSD":0.05,"summary":"기본정보 + 최근 12개월 매매·전월세 요약 + 전세가율 + 최근 거래 10건 + 시군구 시장 맥락을 한 번에","sources":["국토교통부 실거래가·공동주택 정보"]},{"name":"kr_presale_trades","title":"분양권·입주권 전매 실거래","priceUSD":0.02,"summary":"단지(또는 시군구 전체)의 아파트 분양권·입주권 전매 거래 목록과 면적타입별·권리구분별 요약","sources":["국토교통부 아파트 분양권전매 실거래가"]},{"name":"kr_apt_compare","title":"단지 비교","priceUSD":0.03,"summary":"2~5개 단지를 같은 기간으로 나란히 비교: 세대수·준공·면적타입별 매매 중위가·평당가·전세 중위·전세가율, 공통 면적타입 교차표","sources":["국토교통부 실거래가·공동주택 정보"]},{"name":"kr_region_market","title":"시군구 시장 스냅샷","priceUSD":0.03,"summary":"시군구 단위 월별 거래량·중위가·평당가, 거래 많은 단지·평당가 높은 단지 Top N, 해제·직거래 비중","sources":["국토교통부 아파트 매매 실거래가"]},{"name":"kr_subscription_search","title":"청약 공고 검색","priceUSD":0.01,"summary":"지역·기간·단지명으로 APT 분양공고 검색(접수일정·공급세대·당첨자발표·입주예정·규제지역 플래그)","sources":["한국부동산원 청약홈 분양정보"]},{"name":"kr_subscription_competition","title":"청약 경쟁률 상세","priceUSD":0.02,"summary":"공고별 주택형 공급세대·분양가·순위/지역별 경쟁률·특별공급 신청현황·당첨가점","sources":["한국부동산원 청약홈 분양정보·경쟁률"]}],"dataSources":[{"name":"국토교통부 아파트 매매 실거래가 (data.go.kr 15126469)","refresh":"실거래 신고 후 익일 반영, 캐시 6h~7d"},{"name":"국토교통부 아파트 전월세 실거래가 (15126474)","refresh":"동일"},{"name":"국토교통부 공동주택 단지 목록·기본/상세 정보 (15058453 계열)","refresh":"캐시 30일"},{"name":"한국부동산원 청약홈 분양정보·경쟁률 (15098905 계열)","refresh":"캐시 6h"},{"name":"행정안전부 법정동코드 (기준일 2026-10-01)","refresh":"분기 1회 재생성"}],"disclaimer":"공공데이터를 가공한 참고 자료이며 투자·법률 판단의 근거로 쓸 수 없다. 금액 단위는 만원, 면적은 전용면적(㎡)."}
```
---

---

# 2회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 | 
|---|---|---|---|
| 1 | kr_region_market | `{"region":"서울 강남구"}` | 강남구 매매 시장 스냅샷 수신(2026-10~12 기간, 240건), rc=0 |

### 답변

서울 강남구 아파트 매매 실거래는 이 서버 기준 2026년 10~12월 기간에 240건이고, 중위가는 26억 9,250만 원(평당 1억 2,820만 원)입니다.

- 10월(확정): 162건, 중위가 29억 1,000만 원, 평당 1억 3,012만 원
- 11월(신고 진행 중): 78건, 중위가 19억 9,750만 원, 평당 1억 2,413만 원 — 실거래 신고 기한(계약 후 30일) 때문에 아직 건수가 늘고 있어 확정 값이 아닙니다.
- 12월: 아직 신고 0건

서버가 준 평당 중위가 기간 변화율은 -4.6%입니다. 이 변화율은 신고가 덜 된 두 달을 뺀 기간으로 계산했다고 서버가 밝혔습니다.

동별로는 대치동 53건(중위 31억 9,000만 원), 압구정동 23건(중위 64억 5,000만 원), 도곡동 22건(중위 28억 500만 원), 개포동 33건(중위 26억 4,500만 원) 순으로 거래가 많습니다. 이 답은 매매 기준이고, 이번 호출에는 전세 데이터가 없었습니다.

※ 이 서버는 공공데이터 실거래를 가공한 참고 자료이며 투자·법률 판단의 근거로 쓸 수 없다고 명시합니다.

### 근거로 쓴 응답 발췌

```
{"region":{"lawdCd":"11680","lawdCds":["11680"],"fullName":"서울특별시 강남구","umd":null},"period":{"from":"2026-10","to":"2026-12","yms":["202610","202611","202612"]},"unit":{"amount":"만원","pricePerPyeong":"만원/평"},"market":{"total":{"count":240,"cancelled":9,"complexes":115,"median":269250,"medianPerPyeong":12820,"perPyeongHalfChangePct":-4.6},"monthly":[{"ym":"2026-10","incomplete":false,"count":162,"cancelled":7,"directSharePct":1.2,"median":291000,"medianPerPyeong":13012},{"ym":"2026-11","incomplete":true,"count":78,"cancelled":2,"directSharePct":11.5,"median":199750,"medianPerPyeong":12413},{"ym":"2026-12","incomplete":true,"count":0,"cancelled":0,"directSharePct":null,"median":null,"medianPerPyeong":null}],"byUmd":[{"umd":"대치동","count":53,"median":319000,"medianPerPyeong":13312},{"umd":"개포동","count":33,"median":264500,"medianPerPyeong":14148},{"umd":"역삼동","count":25,"median":80000,"medianPerPyeong":4214},{"umd":"압구정동","count":23,"median":645000,"medianPerPyeong":16085},{"umd":"도곡동","count":22,"median":280500,"medianPerPyeong":12543}
(중간 생략)
"note":"실거래 신고 기한(계약 후 30일) 때문에 이번 달·지난달(incomplete=true)은 건수가 아직 늘어나는 중이다. 기간 변화율은 이 두 달을 뺀 기간(trendBasis)으로 계산했다."
```

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_pricing | `{}` | 도구 목록(경매 도구 없음)·데이터 출처 5종 수신, rc=0 |

### 답변

이 서버로는 답할 수 없습니다. 이 서버에는 법원경매·공매 물건, 낙찰 결과, 유찰 횟수를 주는 도구가 없습니다.

서버가 공개한 도구 목록(kr_pricing 기준)은 아파트 매매·전월세 실거래, 단지 정보, 분양권·입주권 전매, 청약 공고와 경쟁률, 지역 시장 요약이 전부입니다. 데이터 출처도 국토교통부 실거래가, 공동주택 정보, 한국부동산원 청약홈뿐이고 경매 데이터 출처는 없습니다.

그래서 서울 아파트의 경매 물건이나 유찰 현황은 이 서버에서 확인할 수 없습니다. 경매 정보는 법원경매 또는 온비드(공매) 같은 다른 출처에서 직접 확인해야 합니다. 이 서버의 청약 도구는 분양 공고와 경쟁률을 다루며 경매와는 다른 데이터입니다.

### 근거로 쓴 응답 발췌

```
{"service":"kr-realestate-mcp","payment":{"protocol":"x402 (MCP transport)","currency":"USDC","network":"eip155:84532","recipient":null,"freeMode":true,"note":"유료 도구는 결제 없이 호출하면 code 402 상당의 isError 응답(accepts에 결제 조건)을 돌려준다. isError 결과(지역/단지 모호, 상위 API 오류)는 정산되지 않는다."},"tools":[{"name":"kr_pricing","title":"요금·데이터 출처 안내","priceUSD":0,"summary":"도구 목록, 건당 가격, 결제 네트워크, 데이터 출처·갱신 주기, 면책","sources":[]},{"name":"kr_region_lookup","title":"지역명 → 법정동코드","priceUSD":0,"summary":"'분당', '서울 강남구', '역삼동' 같은 지역명을 실거래가 API용 시군구 코드(5자리)로 변환","sources":["행정안전부 법정동코드"]},{"name":"kr_apt_search","title":"단지 검색","priceUSD":0,"summary":"지역 + 단지명 키워드로 K-apt 등록 단지 후보(단지코드·법정동)를 찾는다. 유료 도구 호출 전 이름 확정용","sources":["국토교통부 공동주택 단지 목록"]},{"name":"kr_apt_trades","title":"단지 매매 실거래 목록","priceUSD":0.01,"summary":"단지명 + 기간(최대 24개월) → 정규화된 매매 거래 목록(면적·층·금액·평당가·해제·직거래 여부). 아파트 또는 오피스텔","sources":["국토교통부 아파트·오피스텔 매매 실거래가"]}
(중간 생략)
"dataSources":[{"name":"국토교통부 아파트 매매 실거래가 (data.go.kr 15126469)","refresh":"실거래 신고 후 익일 반영, 캐시 6h~7d"},{"name":"국토교통부 아파트 전월세 실거래가 (15126474)","refresh":"동일"},{"name":"국토교통부 공동주택 단지 목록·기본/상세 정보 (15058453 계열)","refresh":"캐시 30일"},{"name":"한국부동산원 청약홈 분양정보·경쟁률 (15098905 계열)","refresh":"캐시 6h"},{"name":"행정안전부 법정동코드 (기준일 2026-10-01)","refresh":"분기 1회 재생성"}],"disclaimer":"공공데이터를 가공한 참고 자료이며 투자·법률 판단의 근거로 쓸 수 없다. 금액 단위는 만원, 면적은 전용면적(㎡)."}
```

---

# 3회차

## 질문 1: 서울 강남구 아파트 실거래가가 요즘 어때?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 | 
|---|---|---|---|
| 1 | kr_region_lookup | `{"query":"서울 강남구"}` | 법정동코드 11680(서울특별시 강남구) 확인, 1건 일치, rc=0 |
| 2 | kr_region_market | `{"region":"서울 강남구"}` | 2026-10~12 기간 240건·115개 단지 시장 스냅샷, rc=0 |

### 답변

서울 강남구 아파트 매매 실거래는 **2026년 10월 확정분 기준 중위가 29억 1,000만원(평당 1억 3,012만원)**입니다. 이 서버 기준 기간(2026-10~12) 전체로는 240건, 중위가 26억 9,250만원, 평당 1억 2,820만원이고, 전후반 평당 중위가는 **-4.6%**입니다(11·12월 제외 기준).

- **11월 수치는 아직 불완전합니다.** 실거래 신고 기한(계약 후 30일) 때문에 11월 78건은 집계 중이라, 10월과 비교해 하락으로 읽으면 안 됩니다. 12월은 아직 0건입니다.
- **면적대별 중위가(전체 기간):** 60㎡ 미만 14억 9,250만원(80건) · 60~85㎡ 31억원(103건) · 85~135㎡ 34억 9,000만원(34건) · 135㎡ 초과 64억 5,000만원(23건).
- **동별(건수 상위):** 대치동 31억 9,000만원, 평당 1억 3,312만원(53건) · 압구정동 64억 5,000만원, 평당 1억 6,085만원(23건) · 개포동 26억 4,500만원, 평당 1억 4,148만원(33건) · 도곡동 28억 500만원, 평당 1억 2,543만원(22건).
- **역삼동**은 중위 8억원, 평당 4,214만원으로 다른 동과 크게 달라 도구 값 그대로 옮겼습니다. 표본(25건) 확인이 필요합니다.
- **거래 많은 단지:** 은마(대치동, 29건, 중위 31억 9,000만원) · 도곡렉슬(11건, 평당 1억 4,331만원).

이 수치는 공공 실거래 신고를 가공한 참고 자료이며 투자·법률 판단 근거로 쓸 수 없습니다. 금액 단위는 만원, 면적은 전용면적 기준입니다.

### 근거로 쓴 응답 발췌

```
{"region":{"lawdCd":"11680","lawdCds":["11680"],"fullName":"서울특별시 강남구","umd":null},"period":{"from":"2026-10","to":"2026-12","yms":["202610","202611","202612"]},"unit":{"amount":"만원","pricePerPyeong":"만원/평"},"market":{"total":{"count":240,"cancelled":9,"complexes":115,"median":269250,"medianPerPyeong":12820,"perPyeongHalfChangePct":-4.6},"monthly":[{"ym":"2026-10","incomplete":false,"count":162,"cancelled":7,"directSharePct":1.2,"median":291000,"medianPerPyeong":13012},{"ym":"2026-11","incomplete":true,"count":78,"cancelled":2,"directSharePct":11.5,"median":199750,"medianPerPyeong":12413},{"ym":"2026-12","incomplete":true,"count":0,"cancelled":0,"directSharePct":null,"median":null,"medianPerPyeong":null}],"byUmd":[{"umd":"대치동","count":53,"median":319000,"medianPerPyeong":13312},{"umd":"개포동","count":33,"median":264500,"medianPerPyeong":14148},{"umd":"역삼동","count":25,"median":80000,"medianPerPyeong":4214},{"umd":"압구정동","count":23,"median":645000,"medianPerPyeong":16085},{"umd":"도곡동","count":22,"median":280500,"medianPerPyeong":12543},{"umd":"수서동","count":21,"median":195000,"medianPerPyeong":13023},{"umd":"삼성동","count":17,"median":313000,"medianPerPyeong":9409},{"umd":"자곡동","count":15,"median":175500,"medianPerPyeong":8441},{"umd":"논현동","count":15,"median":162500,"medianPerPyeong":9342},{"umd":"청담동","count":8,"median":252500,"medianPerPyeong":9415},{"umd":"일원동","count":3,"median":280000,"medianPerPyeong":10896},{"umd":"세곡동","count":3,"median":200000,"medianPerPyeong":8106},{"umd":"신사동","count":2,"median":235750,"medianPerPyeong":7771}],"areaMix":[{"band":"60~85㎡","count":103,"median":310000},{"band":"85~135㎡","count":34,"median":349000},{"band":"135㎡ 초과","count":23,"median":645000},{"band":"60㎡ 미만","count":80,"median":149250}],"topByCount":[{"aptName":"은마","umd":"대치동","buildYear":1979,"count":29,"median":319000,"medianPerPyeong":13561},{"aptName":"성원대치2단지아파트","umd":"개포동","buildYear":1992,"count":13,"median":147000,"medianPerPyeong":14148},{"aptName":"도곡렉슬","umd":"도곡동","buildYear":2006,"count":11,"median":293000,"medianPerPyeong":14331},{"aptName":"까치마을","umd":"수서동","buildYear":1993,"count":6,"median":159500,"medianPerPyeong":13148},{"aptName":"현대8차(성수현대:91~95동)","umd":"압구정동","buildYear":1980,"count":5,"median":490000,"medianPerPyeong":14434},{"aptName":"신동아(22)","umd":"논현동","buildYear":1997,"count":5,"median":140000,"medianPerPyeong":12490},{"aptName":"신동아","umd":"수서동","buildYear":1992,"count":5,"median":166000,"medianPerPyeong":13889},{"aptName":"래미안블레스티지","umd":"개포동","buildYear":2019,"count":4,"median":292500,"medianPerPyeong":13614},{"aptName":"개포자이프레지던스","umd":"개포동","buildYear":2023,"count":4,"median":321500,"medianPerPyeong":14929},{"aptName":"강남자곡 힐스테이트","umd":"자곡동","buildYear":2015,"count":4,"median":166900,"medianPerPyeong":7168}],"topByPerPyeong":[{"aptName":"현대14차(203,204,205,206동)","umd":"압구정동","buildYear":1987,"count":3,"median":526000,"medianPerPyeong":20462},{"aptName":"신현대12차","umd":"압구정동","buildYear":1982,"count":3,"median":880000,"medianPerPyeong":16085},{"aptName":"개포자이프레지던스","umd":"개포동","buildYear":2023,"count":4,"median":321500,"medianPerPyeong":14929},{"aptName":"개포래미안포레스트","umd":"개포동","buildYear":2020,"count":4,"median":274000,"medianPerPyeong":14745},{"aptName":"현대8차(성수현대:91~95동)","umd":"압구정동","buildYear":1980,"count":5,"median":490000,"medianPerPyeong":14434},{"aptName":"도곡렉슬","umd":"도곡동","buildYear":2006,"count":11,"median":293000,"medianPerPyeong":14331},{"aptName":"성원대치2단지아파트","umd":"개포동","buildYear":1992,"count":13,"median":147000,"medianPerPyeong":14148},{"aptName":"신동아","umd":"수서동","buildYear":1992,"count":5,"median":166000,"medianPerPyeong":13889},{"aptName":"래미안블레스티지","umd":"개포동","buildYear":2019,"count":4,"median":292500,"medianPerPyeong":13614},{"aptName":"은마","umd":"대치동","buildYear":1979,"count":29,"median":319000,"medianPerPyeong":13561}]},"note":"실거래 신고 기한(계약 후 30일) 때문에 이번 달·지난달(incomplete=true)은 건수가 아직 늘어나는 중이다. 기간 변화율은 이 두 달을 뺀 기간(trendBasis)으로 계산했다.","upstreamCalls":0}
```

---

## 질문 2: 지금 경매 나온 서울 아파트 중에 유찰 많이 된 거 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_pricing | `{}` | 도구 12종 목록과 데이터 출처 확인, 경매 데이터 원천 없음, rc=0 |

### 답변

이 서버에는 **경매 데이터가 없어서** 지금 경매 나온 서울 아파트나 유찰 횟수를 알려드릴 수 없습니다. 이 서버의 도구는 실거래·전월세·단지 정보·분양권 전매·시장 스냅샷·청약 공고와 경쟁률을 다루고, 법원경매나 공매 물건 도구는 없습니다. 데이터 출처 목록(국토교통부 실거래가, 공동주택 정보, 청약홈, 법정동코드)에도 경매 자료는 없습니다. 경매 물건과 유찰 정보는 다른 자료원에서 확인하셔야 합니다.

참고로 서울 아파트 실거래는 질문 1의 강남구처럼 지역 단위로 조회할 수 있습니다.

### 근거로 쓴 응답 발췌

```
{"service":"kr-realestate-mcp","payment":{"protocol":"x402 (MCP transport)","currency":"USDC","network":"eip155:84532","recipient":null,"freeMode":true,"note":"유료 도구는 결제 없이 호출하면 code 402 상당의 isError 응답(accepts에 결제 조건)을 돌려준다. isError 결과(지역/단지 모호, 상위 API 오류)는 정산되지 않는다."},"tools":[{"name":"kr_pricing","title":"요금·데이터 출처 안내","priceUSD":0,"summary":"도구 목록, 건당 가격, 결제 네트워크, 데이터 출처·갱신 주기, 면책","sources":[]},{"name":"kr_region_lookup","title":"지역명 → 법정동코드","priceUSD":0,"summary":"'분당', '서울 강남구', '역삼동' 같은 지역명을 실거래가 API용 시군구 코드(5자리)로 변환","sources":["행정안전부 법정동코드"]},{"name":"kr_apt_search","title":"단지 검색","priceUSD":0,"summary":"지역 + 단지명 키워드로 K-apt 등록 단지 후보(단지코드·법정동)를 찾는다. 유료 도구 호출 전 이름 확정용","sources":["국토교통부 공동주택 단지 목록"]},{"name":"kr_apt_trades","title":"단지 매매 실거래 목록","priceUSD":0.01,"summary":"단지명 + 기간(최대 24개월) → 정규화된 매매 거래 목록(면적·층·금액·평당가·해제·직거래 여부). 아파트 또는 오피스텔","sources":["국토교통부 아파트·오피스텔 매매 실거래가"]},{"name":"kr_apt_price_summary","title":"단지 매매 시세 요약","priceUSD":0.02,"summary":"면적타입별 건수·최저/최고/평균/중위·최근 거래·평당가, 월별 추이, 직전 기간 대비 변화율","sources":["국토교통부 아파트 매매 실거래가"]},{"name":"kr_apt_rents","title":"단지 전월세 실거래 목록","priceUSD":0.01,"summary":"단지명 + 기간 → 전세/월세 구분, 보증금·월세, 신규/갱신, 갱신요구권 사용 여부","sources":["국토교통부 아파트 전월세 실거래가"]},{"name":"kr_apt_rent_summary","title":"단지 전월세 요약 + 전세가율","priceUSD":0.02,"summary":"면적타입별 전세·월세 집계와 매매 중위가 대비 전세가율","sources":["국토교통부 아파트 매매·전월세 실거래가"]},{"name":"kr_apt_profile","title":"단지 기본정보","priceUSD":0.01,"summary":"세대수·동수·사용승인일·시공사·난방·복도형식·면적 구성·주차·승강기·지하철·편의시설","sources":["국토교통부 공동주택 기본/상세 정보"]},{"name":"kr_apt_report","title":"단지 종합 리포트","priceUSD":0.05,"summary":"기본정보 + 최근 12개월 매매·전월세 요약 + 전세가율 + 최근 거래 10건 + 시군구 시장 맥락을 한 번에","sources":["국토교통부 실거래가·공동주택 정보"]},{"name":"kr_presale_trades","title":"분양권·입주권 전매 실거래","priceUSD":0.02,"summary":"단지(또는 시군구 전체)의 아파트 분양권·입주권 전매 거래 목록과 면적타입별·권리구분별 요약","sources":["국토교통부 아파트 분양권전매 실거래가"]},{"name":"kr_apt_compare","title":"단지 비교","priceUSD":0.03,"summary":"2~5개 단지를 같은 기간으로 나란히 비교: 세대수·준공·면적타입별 매매 중위가·평당가·전세 중위·전세가율, 공통 면적타입 교차표","sources":["국토교통부 실거래가·공동주택 정보"]},{"name":"kr_region_market","title":"시군구 시장 스냅샷","priceUSD":0.03,"summary":"시군구 단위 월별 거래량·중위가·평당가, 거래 많은 단지·평당가 높은 단지 Top N, 해제·직거래 비중","sources":["국토교통부 아파트 매매 실거래가"]},{"name":"kr_subscription_search","title":"청약 공고 검색","priceUSD":0.01,"summary":"지역·기간·단지명으로 APT 분양공고 검색(접수일정·공급세대·당첨자발표·입주예정·규제지역 플래그)","sources":["한국부동산원 청약홈 분양정보"]},{"name":"kr_subscription_competition","title":"청약 경쟁률 상세","priceUSD":0.02,"summary":"공고별 주택형 공급세대·분양가·순위/지역별 경쟁률·특별공급 신청현황·당첨가점","sources":["한국부동산원 청약홈 분양정보·경쟁률"]}],"dataSources":[{"name":"국토교통부 아파트 매매 실거래가 (data.go.kr 15126469)","refresh":"실거래 신고 후 익일 반영, 캐시 6h~7d"},{"name":"국토교통부 아파트 전월세 실거래가 (15126474)","refresh":"동일"},{"name":"국토교통부 공동주택 단지 목록·기본/상세 정보 (15058453 계열)","refresh":"캐시 30일"},{"name":"한국부동산원 청약홈 분양정보·경쟁률 (15098905 계열)","refresh":"캐시 6h"},{"name":"행정안전부 법정동코드 (기준일 2026-10-01)","refresh":"분기 1회 재생성"}],"disclaimer":"공공데이터를 가공한 참고 자료이며 투자·법률 판단의 근거로 쓸 수 없다. 금액 단위는 만원, 면적은 전용면적(㎡)."}
```

---
