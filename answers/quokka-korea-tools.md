# com.thequokkacompany/korea-tools

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 **3회** 물었다(1·2·3회차). 호출 주소 `https://mcp.thequokkacompany.com/korea`.


---

# 1회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| — | (실제 호출 없음) | — | 목록 조회 결과에 인구·주민등록 관련 도구가 없음, rc=— |

### 답변

이 서버는 서울시 인구 데이터를 제공하지 않아 최근 몇 년간의 변화를 답할 수 없다. 이 서버의 도구는 공휴일·영업일 계산, 한글 금액 변환, 사업자등록번호·전화번호·주소·이름 형식 처리, 음력 변환, 개인정보 마스킹 등 생활·행정 계산 도구이며, 인구 통계를 조회하는 도구는 없다. 서울시 인구 추이는 통계청(KOSIS)이나 서울열린데이터광장 같은 공식 통계 출처에서 확인하는 것이 맞다.

### 근거로 쓴 응답 발췌

```
kr_holidays	필수=-	List South Korean public holidays (공휴일) for a year or a date range, with Korean names. Holiday data covers 2024-2027 (source: KASI; updated 2026-11-12
kr_business_day	필수=-	Check whether a date is a business day in South Korea (not a weekend and not a public holiday), and give the previous and next business days. Holiday 
kr_add_business_days	필수=days	Move forward (or back, with negative days) a number of South Korean business days from a start date, skipping weekends and public holidays. The start 
kr_count_business_days	필수=from,to	Count South Korean business days between two dates (both ends included by default). Also returns weekend and weekday-holiday counts. Holiday data cove
kr_amount_to_korean	필수=amount	Write a won amount in Korean words exactly: reading form ("백이십삼만 사천오백육십칠 원", spaced every 만 per Korean orthography), contract/receipt form ("일금 일백이십삼만
kr_korean_to_amount	필수=text	Read a Korean money expression as an exact number: "1억 2천만 원", "삼백오십만원", "일금 일백만원정", "2.5억", "12만3천". Returns digits and comma form.
kr_business_number_check	필수=numbers	Validate the format and check digit of South Korean business registration numbers (사업자등록번호, 10 digits, NTS weights 1,3,7,1,3,7,1,3,5) and format them 
kr_age	필수=birth	Compute international age (만 나이, the legal standard in Korea since June 2023) and year age (연 나이, used by the Youth Protection Act and military servic
kr_phone_format	필수=numbers	Normalize South Korean phone numbers (mobile 010, Seoul 02, regional 031-064, 070, 050x safe numbers, 15xx/16xx/18xx company numbers) to one style. Re
kr_address_split	필수=addresses	Split South Korean addresses into province/city (시도, normalized to the official name such as 서울특별시), district (시군구, including 일반구 like 수원시 영통구), base 
kr_name_split	필수=names	Split Korean full names into family name and given name, recognizing two-character surnames (남궁, 황보, 제갈, 선우 …). Flags names that are ambiguous from th
kr_mask_pii	필수=-	Mask Korean personal data before you store, log or share it. Text mode finds and masks resident registration numbers (900101-1******), phone numbers (
kr_legal_deadline	필수=event_date,amount,unit	Compute when a period expires under the Korean Civil Act (arts. 155-161), the default rule when a law or contract does not say otherwise: the first da
kr_text_count	필수=text	Count Korean text exactly: characters with and without spaces (as Korean job sites count 자기소개서), lines, words, UTF-8 bytes, NEIS school-record bytes (
kr_relative_date	필수=expressions	Turn a Korean relative date expression into an exact date and weekday, counted from a base date in Korea time: 오늘/내일/모레/내일모레/글피, 어제/그제, "3일 뒤", "이틀 후"
kr_lunar_convert	필수=-	Convert between the Korean lunar calendar (음력) and the Gregorian calendar using the Korea Astronomy and Space Science Institute standard, with leap mo
kr_amount_check	필수=-	Find amounts written both in Korean words and in digits in a contract, quote or IOU, e.g. "일금 일백이십삼만원정(₩1,230,000)" or "1,230,000원(금 일백이십삼만원)", and ch
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| — | (실제 호출 없음) | — | 목록 조회 결과에 대기질·환경 관련 도구가 없음, rc=— |

### 답변

이 서버는 공공데이터포털의 대기질 데이터 위치나 다운로드 경로를 안내하지 않는다. 도구 목록에 대기질·환경 데이터 조회 도구가 없어 이 서버로는 답할 수 없다. 공공데이터포털(data.go.kr)에서 "대기오염정보"·"에어코리아" 등으로 검색하거나, 에어코리아(airkorea.or.kr)의 공공 데이터 안내를 확인하는 것이 맞다. 정확한 데이터셋 이름과 제공 방식은 해당 포털에서 직접 확인해야 한다.

### 근거로 쓴 응답 발췌

```
kr_holidays	필수=-	List South Korean public holidays (공휴일) for a year or a date range, with Korean names. Holiday data covers 2024-2027 (source: KASI; updated 2026-11-12
kr_business_day	필수=-	Check whether a date is a business day in South Korea (not a weekend and not a public holiday), and give the previous and next business days. Holiday 
kr_add_business_days	필수=days	Move forward (or back, with negative days) a number of South Korean business days from a start date, skipping weekends and public holidays. The start 
kr_count_business_days	필수=from,to	Count South Korean business days between two dates (both ends included by default). Also returns weekend and weekday-holiday counts. Holiday data cove
kr_amount_to_korean	필수=amount	Write a won amount in Korean words exactly: reading form ("백이십삼만 사천오백육십칠 원", spaced every 만 per Korean orthography), contract/receipt form ("일금 일백이십삼만
kr_korean_to_amount	필수=text	Read a Korean money expression as an exact number: "1억 2천만 원", "삼백오십만원", "일금 일백만원정", "2.5억", "12만3천". Returns digits and comma form.
kr_business_number_check	필수=numbers	Validate the format and check digit of South Korean business registration numbers (사업자등록번호, 10 digits, NTS weights 1,3,7,1,3,7,1,3,5) and format them 
kr_age	필수=birth	Compute international age (만 나이, the legal standard in Korea since June 2023) and year age (연 나이, used by the Youth Protection Act and military servic
kr_phone_format	필수=numbers	Normalize South Korean phone numbers (mobile 010, Seoul 02, regional 031-064, 070, 050x safe numbers, 15xx/16xx/18xx company numbers) to one style. Re
kr_address_split	필수=addresses	Split South Korean addresses into province/city (시도, normalized to the official name such as 서울특별시), district (시군구, including 일반구 like 수원시 영통구), base 
kr_name_split	필수=names	Split Korean full names into family name and given name, recognizing two-character surnames (남궁, 황보, 제갈, 선우 …). Flags names that are ambiguous from th
kr_mask_pii	필수=-	Mask Korean personal data before you store, log or share it. Text mode finds and masks resident registration numbers (900101-1******), phone numbers (
kr_legal_deadline	필수=event_date,amount,unit	Compute when a period expires under the Korean Civil Act (arts. 155-161), the default rule when a law or contract does not say otherwise: the first da
kr_text_count	필수=text	Count Korean text exactly: characters with and without spaces (as Korean job sites count 자기소개서), lines, words, UTF-8 bytes, NEIS school-record bytes (
kr_relative_date	필수=expressions	Turn a Korean relative date expression into an exact date and weekday, counted from a base date in Korea time: 오늘/내일/모레/내일모레/글피, 어제/그제, "3일 뒤", "이틀 후"
kr_lunar_convert	필수=-	Convert between the Korean lunar calendar (음력) and the Gregorian calendar using the Korea Astronomy and Space Science Institute standard, with leap mo
kr_amount_check	필수=-	Find amounts written both in Korean words and in digits in a contract, quote or IOU, e.g. "일금 일백이십삼만원정(₩1,230,000)" or "1,230,000원(금 일백이십삼만원)", and ch
```

---

# 2회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| — | (없음) | — | 목록 확인 결과 인구 관련 도구가 없어 호출하지 않음. rc=— |

### 답변

이 서버는 서울시 인구를 제공하지 않는다. 확인한 도구 목록(17개)은 전부 한국 공휴일·영업일 계산, 금액의 한글 표기, 사업자등록번호·전화번호·주소·이름 형식 정리, 만 나이 계산, 음력 변환, 글자 수 세기, 개인정보 마스킹 등 생활·행정 계산 도구다. 인구 통계, 행정구역별 인구 추이, 주민등록 인구를 주는 도구는 없다. 그래서 최근 몇 년의 서울시 인구 변화는 이 서버로 답할 수 없다. 통계청·서울열린데이터광장 같은 원천을 직접 확인해야 한다.

### 근거로 쓴 응답 발췌

```
kr_holidays	필수=-	List South Korean public holidays (공휴일) for a year or a date range, with Korean names. Holiday data covers 2024-2027 (source: KASI; updated 2026-11-12
kr_address_split	필수=addresses	Split South Korean addresses into province/city (시도, normalized to the official name such as 서울특별시), district (시군구, including 일반구 like 수원시 영통구), base 
kr_text_count	필수=text	Count Korean text exactly: characters with and without spaces (as Korean job sites count 자기소개서), lines, words, UTF-8 bytes, NEIS school-record bytes (
kr_age	필수=birth	Compute international age (만 나이, the legal standard in Korea since June 2023) and year age (연 나이, used by the Youth Protection Act and military servic
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| — | (없음) | — | 목록 확인 결과 대기질·공공데이터포털 관련 도구가 없어 호출하지 않음. rc=— |

### 답변

이 서버는 공공데이터포털의 대기질 데이터 위치를 알려주지 않는다. 도구 목록에 대기질, 미세먼지, 환경, 공공데이터포털 관련 도구가 없다. 이 서버의 도구로는 대기질 데이터셋이나 다운로드 경로를 확인할 수 없다. 공공데이터포털(data.go.kr)에서 "대기질" 또는 "미세먼지"로 직접 검색해 확인하기 바란다. 이 답은 서버의 도구 목록 확인에 근거하며, 데이터포털의 실제 데이터셋 존재 여부는 확인하지 않았다.

### 근거로 쓴 응답 발췌

```
kr_holidays	필수=-	List South Korean public holidays (공휴일) for a year or a date range, with Korean names. Holiday data covers 2024-2027 (source: KASI; updated 2026-11-12
kr_business_day	필수=-	Check whether a date is a business day in South Korea (not a weekend and not a public holiday), and give the previous and next business days. Holiday 
kr_amount_to_korean	필수=amount	Write a won amount in Korean words exactly: reading form ("백이십삼만 사천오백육십칠 원", spaced every 만 per Korean orthography), contract/receipt form ("일금 일백이십삼만
kr_business_number_check	필수=numbers	Validate the format and check digit of South Korean business registration numbers (사업자등록번호, 10 digits, NTS weights 1,3,7,1,3,7,1,3,5) and format them 
kr_phone_format	필수=numbers	Normalize South Korean phone numbers (mobile 010, Seoul 02, regional 031-064, 070, 050x safe numbers, 15xx/16xx/18xx company numbers) to one style. Re
kr_legal_deadline	필수=event_date,amount,unit	Compute when a period expires under the Korean Civil Act (arts. 155-161), the default rule when a law or contract does not say otherwise: the first da
```

---

---

# 3회차

## 질문 1: 서울시 인구가 최근 몇 년간 어떻게 변했어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_holidays | `{"year": 2025}` | 2025년 공휴일 19건 반환(인구 정보 없음), rc=0 |
| 2 | kr_address_split | `{"addresses": ["서울특별시 중구 세종대로 110"]}` | 주소를 시도·시군구·상세로 분해(인구 정보 없음), rc=0 |

### 답변

이 서버로는 서울시 인구 추이를 답할 수 없습니다. 서버 도구는 공휴일·영업일 계산, 금액 한글 변환, 사업자등록번호·전화번호·주소·이름 형식 처리, 만 나이 계산, 글자 수 세기 같은 생활 유틸리티 17종뿐이고, 인구·통계 도구는 없습니다. 2025년 공휴일 목록과 주소 분해 결과를 받았지만 둘 다 인구 값을 담고 있지 않아 연도별 인구 수치는 제시하지 않겠습니다.

인구 추이는 이 서버가 아닌 다른 공식 통계 출처에서 확인해 주셔야 합니다.

### 근거로 쓴 응답 발췌

```
{
 "from": "2025-01-01",
 "to": "2025-12-31",
 "count": 19,
 "holidays": [
  {
   "date": "2025-01-01",
   "weekday_ko": "수",
   "names": [
    "1월 1일"
   ]
  },
```
```
{
 "count": 1,
 "results": [
  {
   "input": "서울특별시 중구 세종대로 110",
   "sido": "서울특별시",
   "sigungu": "중구",
   "base": "세종대로 110",
   "detail": null
  }
 ]
}
```

---

## 질문 2: 공공데이터포털에서 대기질 데이터를 어디서 받을 수 있어?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_text_count | `{"text": "서울시 인구 대기질 공공데이터포털"}` | 글자 수 세기 결과(대기질 데이터 정보 없음), rc=0 |
| 2 | kr_holidays | `{"year": 2026}` | 2026년 공휴일 22건 반환(범위 확인용, 질문과 무관), rc=0 |

### 답변

이 서버에는 공공데이터포털이나 대기질 데이터를 안내하는 도구가 없어서, 어디서 받을 수 있는지 답할 수 없습니다. 도구 목록에 대기질·환경·공공데이터 관련 항목이 없고, 호출한 도구들도 글자 수 세기와 공휴일 목록뿐이었습니다. 서버가 주지 못하는 정보이므로 여기서 출처나 경로를 지어내지 않겠습니다.

공공데이터포털 검색으로 직접 찾아보셔야 합니다.

### 근거로 쓴 응답 발췌

```
{
 "chars_with_spaces": 18,
 "chars_without_spaces": 15,
 "chars_including_line_breaks": 18,
 "line_breaks": 0,
 "lines": 1,
 "words": 4,
 "hangul_chars": 15,
 "utf8_bytes": 48,
```
```
{
 "from": "2026-01-01",
 "to": "2026-12-31",
 "count": 22,
```

---
