# it.marketpilot/marketpilot

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://api.marketpilot.it/mcp`.


---

# 1회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_products | `{}` | 주문 가능 상품 목록 반환(응답 크기 29.3KB, 하네스가 전문을 파일로 저장해 미리보기 약 2KB만 확인), rc=0 |

### 답변

이 서버로는 "많이 팔리는 상품"을 알 수 없습니다. `list_products`는 주문 가능한 상품의 ID·이름·분류·단가·최소/최대 수량만 주고, 판매량이나 인기 순위 필드는 없습니다. 그래서 순위를 추측해서 말씀드리지 않겠습니다.

확인된 것은 상품 목록뿐입니다. 제가 본 미리보기 범위에서는 이미지 보정(3,000원)과 촬영팀 지역별 상품(서울·인천 500,000원, 제주도 900,000원 등)이 보였습니다. 목록 전체는 제가 열람하지 못해 다 확인하지 못했습니다. 판매 순위가 필요하면 이 서버 밖의 자료를 보셔야 합니다.

### 근거로 쓴 응답 발췌

```
[
  {
    "productId": 112,
    "productName": "이미지 보정",
    "category": "이미지 보정",
    "unitPrice": 3000,
    "hasCustomPrice": false,
    "minOrderUnit": null,
    "maxOrderUnit": null,
    "aiOrderable": true,
    "aiOrderableReason": null
  },
  {
    "productId": 122,
    "productName": "서울, 인천",
    "category": "촬영팀 > 촬영팀",
    "unitPrice": 500000,
    "hasCustomPrice": false,
    "minOrderUnit": 1,
    "maxOrderUnit": null,
    "aiOrderable": true,
    "aiOrderableReason": null
  },
  {
    "productId": 127,
    "productName": "제주도",
    "category": "촬영팀 > 촬영팀",
    "unitPrice": 900000,
    "hasCustomPrice": false,
    "minOrderUnit": 1,
    "maxOrderUnit": null,
    "aiOrderable": true,
    "aiOrderableReason": null
  },
  {
    "productId": 128,
    "productName": "이 외 지역은 문의해주세요!",
    "category": "촬영팀 > 촬영팀",
    "unitPrice": null,
    "hasCustomPrice": false,
    "minOrderUnit": null,
    "maxOrderUnit": null,
    "aiOrderable": false,
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | whoami | `{}` | 전체 11개 도구와 권한 그룹 반환. 예약 관련 도구는 없음, rc=0 |

### 답변

이 서버에는 **예약 기능이 없습니다.** 도구 목록에 예약 조회나 예약 생성 도구가 없습니다.

할 수 있는 것은 아래와 같습니다.
- 상품 조회(`list_products`, `get_product`)와 매장 검색(`search_places`)
- 카드 결제 링크 발행(`create_checkout`)과 결제 상태 확인(`get_checkout_status`). 예약이 아니라 상품 결제입니다.
- 상담·견적 문의 접수(`submit_inquiry`). 담당자가 영업일 1일 이내 이메일로 회신한다고 적혀 있습니다.

예약처럼 보이는 일을 원하시면 상품을 골라 결제 링크를 만들거나, 상담 문의를 넣는 방식이 가장 가깝습니다. 그 밖의 예약은 이 서버가 제공하지 않습니다.

### 근거로 쓴 응답 발췌

```
  "identity": {
    "keyId": null,
    "role": "anonymous",
    "설명": "키 없이 접속했어요. 둘러보기·카드 결제 링크·상담 문의·회원가입은 바로 되고, 계정이 필요한 툴은 부르면 앱이 계정 연결 버튼을 띄워요."
  },
  "totalTools": 11,
  "availableGroups": [
    {
      "key": "shop",
      "label": "둘러보기·카드 결제 링크",
      "summary": "상품 조회, 매장 검색, 카드 결제 링크 발행·상태 확인, 상담 문의. 키 없이도 열려요.",
      "audience": "shopper",
      "tools": [
        "list_products",
        "get_product",
        "search_places",
        "create_checkout",
        "get_checkout_status",
        "submit_inquiry"
      ],
```

---

---

# 2회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_products | `{}` | 주문 가능 상품 목록(상품ID·이름·분류·단가·최소/최대 수량·aiOrderable) 반환, 출력이 30000바이트에서 잘림, rc=0 |

### 답변

이 서버로는 "요즘 많이 팔리는 상품"을 가려낼 수 없습니다. 서버의 `list_products`는 주문 가능한 마케팅 상품의 카탈로그만 줄 뿐, 판매량·인기순·기간별 판매 데이터를 주지 않습니다. 그래서 어떤 상품이 많이 팔리는지는 이 도구로 답할 수 없습니다.

카탈로그에서 확인되는 것은 다음과 같습니다(단가는 서버 표기 그대로, 원 단위).
- 언론배포(일반보도·병원보도·금융보도·창업/프랜차이즈보도 등) 여러 등급이 있고, 예: 일반보도(베이직) 90,000원, 일반보도(스탠다드) 150,000원.
- 세팅 패키지(추천 패키지 분류) 여러 종, 예: 세팅 패키지 — A 기본 200,000원.
- 명함·스티커·현수막·포스터 등 제작물.
- 쿠팡·구글·메타 광고 등은 목록에 있으나 aiOrderable=false라 이 경로로 주문할 수 없고 웹사이트 문의로 안내해야 합니다.

응답 출력이 30000바이트에서 잘려 목록 뒤쪽은 확인하지 못했습니다.

### 근거로 쓴 응답 발췌

```
[
  {
    "productId": 112,
    "productName": "이미지 보정",
    "category": "이미지 보정",
    "unitPrice": 3000,
    "hasCustomPrice": false,
    "minOrderUnit": null,
    "maxOrderUnit": null,
    "aiOrderable": true,
    "aiOrderableReason": null
  },
  {
    "productId": 142,
    "productName": "일반보도(베이직)",
    "category": "언론배포 > 일반보도",
    "unitPrice": 90000,
    "hasCustomPrice": false,
    "minOrderUnit": null,
    "maxOrderUnit": null,
    "aiOrderable": true,
    "aiOrderableReason": null
  },
  {
    "productId": 203,
    "productName": "세팅 패키지 — C 촬영 포함 (제주도)",
    "category": "추천 패키지",
    "unitPrice": 1100000,
    "hasCustomPrice": false,
    "minOrderUnit": null,
    "maxOrderUnit": null,
    "aiOrderable": true,
    "aiOrderableReason": null
  },
  {
    "productId": 282,
    "productName": "플레이스 진단 보고서",
    "category": "추천 패키지",
    "unitPrice": 100000,
    "hasCustomPrice": false,
    "minOrderUnit": null,
    "maxOrderUnit": null,
    "aiOrderable": false,
    "aiOrderableReason": "매장을 골라 받을 번호를 적어야 만들어지는 보고서라 웹 신청 화면에서만 받아요: https://www.marketpilot.it/services/place-report/apply"
  },
```
(출력 잘림: 30000바이트 상한에서 끊김, rc=0)

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | whoami | `{}` | 키 없이 접속(role=anonymous), 도구 11종, 그룹은 둘러보기·카드 결제 링크(shop)·회원가입·사장님 계산기·(연결 시) 주문·포인트·정부지원사업 등. 예약 관련 그룹·도구 없음, rc=0 |

### 답변

이 서버에는 **예약 기능이 없습니다.** `whoami`가 알려주는 도구 11종 어디에도 예약 도구는 없습니다. 서버가 주는 가장 가까운 것은 다음 셋뿐이며, 셋 다 예약이 아닙니다.
- **카드 결제 링크(create_checkout)**: 상품 ID와 수량으로 결제 링크를 만드는 것입니다. 예약이 아니라 구매입니다.
- **상담·견적 문의(submit_inquiry)**: 담당자가 영업일 1일 이내에 이메일로 회신합니다. 일정 확정이 아닙니다.
- **플레이스 진단 보고서**: 목록에 있으나 aiOrderable=false이고, 웹 신청 화면(https://www.marketpilot.it/services/place-report/apply)에서만 받을 수 있다고 적혀 있습니다.

따라서 "이 서비스로 예약"에 해당하는 것은 이 서버로 할 수 없습니다. 날짜·시간을 잡는 예약은 서버가 제공하지 않으므로, 이 도구로는 확인해 드릴 수 없습니다. 촬영 관련 상품(촬영팀 분류)이 있으나 이것도 주문·문의 대상이며 예약 슬롯 조회는 없습니다.

참고: 질문 2는 도구를 1회만 불렀습니다. 예약 도구가 목록에 없음을 `whoami`로 확인한 뒤 더 부를 대상이 없었습니다.

### 근거로 쓴 응답 발췌

```
{
  "identity": {
    "keyId": null,
    "role": "anonymous",
    "adminUserId": null,
    "userId": null,
    "readOnly": false,
    "설명": "키 없이 접속했어요. 둘러보기·카드 결제 링크·상담 문의·회원가입은 바로 되고, 계정이 필요한 툴은 부르면 앱이 계정 연결 버튼을 띄워요."
  },
  "permissions": {
    "readOnly": false,
    "allowGroups": null,
    "denyGroups": [],
    "설명": "이 키에는 추가 제한이 없어요. 역할(role)로만 범위가 정해져요."
  },
  "catalogVersion": "v1189pge",
  "totalTools": 11,
  "availableGroups": [
    {
      "key": "shop",
      "label": "둘러보기·카드 결제 링크",
      "summary": "상품 조회, 매장 검색, 카드 결제 링크 발행·상태 확인, 상담 문의. 키 없이도 열려요.",
      "audience": "shopper",
      "tools": [
        "list_products",
        "get_product",
        "search_places",
        "create_checkout",
        "get_checkout_status",
        "submit_inquiry"
      ],
```

---

# 3회차

## 질문 1: 요즘 많이 팔리는 상품이 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_products | `{}` | 상품 목록 응답 수신(원문 29.3KB, 하네스가 파일로 저장해 화면 미리보기만 표시됨), rc=0 |
| 2 | list_products | `{}` | 같은 목록을 상품ID·이름·분류·단가·주문가능 여부만 뽑아 111건 전량 확인, rc=0 |

### 답변

이 서버에서는 "많이 팔리는 상품"을 알 수 없습니다. 제가 호출할 수 있는 도구에는 판매량·인기순·주문 건수를 주는 것이 없습니다. `list_products`는 주문 가능한 상품 카탈로그(111건)만 줍니다. 상품 이름·분류·단가·주문 가능 여부는 확인됐지만, 어떤 상품이 실제로 많이 팔리는지는 이 응답에 없습니다.

참고로 카탈로그에서 보이는 것은 다음과 같습니다.
- 언론배포(일반보도·병원보도·금융보도 등 다수, 9만~49만 원대 등 단가 표기)
- 추천 패키지(세팅 패키지 A·B·C, 20만~110만 원대)
- 촬영팀(지역별 촬영, 50만~90만 원대, 이 외 지역은 문의)
- 주문 가능 여부가 False인 항목 다수(문의·견적형, 중국 플랫폼, 해외보도 등)

판매 실적을 알고 싶으시면 이 서버 밖의 판매 데이터가 필요합니다. 이 서버는 그 정보를 주지 않습니다.

### 근거로 쓴 응답 발췌

```
[호출 2 · list_products 전량 요약 중 발췌]
111
112 이미지 보정 | 이미지 보정 | 3000 | True
122 서울, 인천 | 촬영팀 > 촬영팀 | 500000 | True
142 일반보도(베이직) | 언론배포 > 일반보도 | 90000 | True
203 세팅 패키지 — C 촬영 포함 (제주도) | 추천 패키지 | 1100000 | True
204 세팅 패키지 — B 최적화 | 추천 패키지 | 300000 | True
208 세팅 패키지 — A 기본 | 추천 패키지 | 200000 | True
272 샤오홍슈 체험단 모집 (10인, 매장 방문형) | 중국 플랫폼 > 샤오홍슈 | 250000 | False
333 옥외광고 견적 상담 | 옥외광고 > 옥외광고 견적 | 0 | False
```

---

## 질문 2: 이 서비스로 예약할 수 있는 게 뭐가 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | list_products | `{}` | 상품 카탈로그 111건 수신, 예약 항목은 없음, rc=0 |
| 2 | whoami | `{}` | 접속 권한·쓸 수 있는 도구 그룹 확인(키 없이 접속, anonymous), rc=0 |

### 답변

이 서버에는 **예약 기능이 없습니다.** 시간·좌석·날짜를 잡는 도구가 없고, 카탈로그 111건도 모두 예약이 아니라 상품 주문입니다. 제가 확인한 범위에서 할 수 있는 일은 다음과 같습니다.

- **상품 주문(카드 결제 링크)**: 주문 가능(`aiOrderable=True`)으로 표시된 상품은 결제 링크로 주문할 수 있습니다. 예: 촬영팀 지역별 촬영 패키지, 추천 패키지, 일반·병원·금융 등 보도자료 배포. 링크 발행 도구(`create_checkout`)와 결제 상태 확인 도구(`get_checkout_status`)가 있습니다.
- **상담·견적 문의**: `aiOrderable=False`인 상품(견적형·복잡한 건)이나 카탈로그에 없는 것은 상담 문의(`submit_inquiry`)로 접수할 수 있습니다. 담당자가 영업일 1일 이내에 이메일로 회신한다고 적혀 있습니다.
- **매장 검색**: 네이버 플레이스 업체를 찾는 도구(`search_places`)가 있지만, 예약과는 무관합니다.

계정이 필요한 기능(포인트 주문, 정부지원사업 매칭, 나라장터 입찰)은 키 없이 접속한 현재 상태에서는 열려 있지 않습니다. 계정 연결 후 쓸 수 있다고 안내됩니다. 마케팅 추천·상담과 뉴스기사 발행도 계정 연결 후 열린다고 안내됩니다.

따라서 "예약"으로 이해하실 수 있는 것은 **상품 주문(결제 링크)이나 상담 문의**뿐입니다. 시간 예약은 이 서버로는 할 수 없습니다.

### 근거로 쓴 응답 발췌

```
whoami 응답 (발췌, 원문 줄 그대로):
  "role": "anonymous",
  "설명": "키 없이 접속했어요. 둘러보기·카드 결제 링크·상담 문의·회원가입은 바로 되고, 계정이 필요한 툴은 부르면 앱이 계정 연결 버튼을 띄워요."
  "key": "shop", "label": "둘러보기·카드 결제 링크", ... "tools": ["list_products", "get_product", "search_places", "create_checkout", "get_checkout_status", "submit_inquiry"]
  "key": "customer_order", "label": "주문·포인트 (본인)", "howTo": "이 그룹의 툴을 그냥 부르세요. 앱이 마켓파일럿 계정 연결(로그인) 버튼을 띄우고, 연결되면 같은 요청이 이어져요."
  "key": "support_program", "label": "정부지원사업"
  "key": "procurement", "label": "나라장터 입찰"
  "totalTools": 11
```
