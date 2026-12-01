# app.apick/finance

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 호출 주소 `https://apick.app/mcp/finance`.
> **2·3회차를 묻지 않았다** — 두 질문에 맞는 도구가 목록에 없어 답변자가 도구를 부르지 않았다 — 1회차에서 멈췄다. 판정은 grades/의 해당 서버 항목에 있다.


---

# 1회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| — | (호출 없음) | — | 목록에 기업 재무·실적 도구가 없어 호출하지 않음 |

### 답변

이 서버(apick finance)는 삼성전자의 매출·영업이익을 제공하지 않습니다. 도구 목록에 기업 재무제표나 실적을 다루는 도구가 없습니다. 이 서버의 도구는 계좌 예금주 조회·1원 송금 인증, 은행 코드, 원화 환율, 대출·국제금리, 가상자산 시세(김치프리미엄)입니다. 그래서 매출이나 영업이익 수치를 드릴 수 없고, 제 지식으로 채우지도 않았습니다. 실적은 전자공시시스템(DART)이나 회사의 공시 자료에서 확인하시는 것이 맞습니다.

### 근거로 쓴 응답 발췌

```
transfer_1won	필수=account_num	Send a 1 KRW verification deposit to a Korean bank account and return the 4-character verification code printed on the transaction. 대한민국 은행 계좌로 1원을 입금
account_realname	필수=account_num	Look up the account holder name of a Korean bank account. 대한민국 은행 계좌의 예금주명을 조회합니다. 송금 전 예금주 확인 등에 사용합니다. bank_code 또는 bank_name 중 하나는 입력해야 합니다. [호출당 6
bank_code	필수=-	List Korean bank codes and names. 대한민국 은행 코드·은행명 전체 목록을 반환합니다. transfer_1won, account_realname Tool의 bank_code 입력값을 찾을 때 사용합니다. 무료입니다. [무료]
crypto_market	필수=-	Compare Korean-won crypto prices with global USDT prices and return the Korea premium (kimchi premium) per coin. 국내외 주요 거래소의 실시간 시세를 모아 원화 환산 기준가와 한국 
exchange_rate	필수=-	Monthly and yearly average exchange rates, plus daily base rates, against the Korean won (KRW) for about 50 major currencies. 원화 기준 주요 통화의 월평균·연평균 환율(
loan_interest_rate	필수=-	Daily fixed base rates and yields by loan term for the requested business day. 대출기간별 고정기준금리와 유통수익률을 일자별로 조회합니다. date(YYYYMMDD)를 생략하면 오늘이고, 영업일 기준이며 비영
intl_interest_rate	필수=-	Daily international interest rates (overnight RFRs such as SOFR and ESTR, term rates and CIRR) by currency and term. SOFR·ESTR·TONA 등 국제금리와 통화별 중장기 고시
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| — | (호출 없음) | — | 목록에 주식·시가총액 도구가 없어 호출하지 않음 |

### 답변

이 서버는 코스피 시가총액 상위 종목을 제공하지 않습니다. 목록에 주식 시세나 시가총액을 다루는 도구가 없고, 가상자산 시세(crypto_market)는 코인만 다룹니다. 그래서 지금 상위 종목을 알려드릴 수 없고, 제 지식으로 답하지도 않았습니다. 한국거래소(KRX) 정보데이터시스템이나 증권사 시세 화면에서 실시간 순위를 확인하시는 것이 정확합니다.

### 근거로 쓴 응답 발췌

```
crypto_market	필수=-	Compare Korean-won crypto prices with global USDT prices and return the Korea premium (kimchi premium) per coin. 국내외 주요 거래소의 실시간 시세를 모아 원화 환산 기준가와 한국 
```

---
