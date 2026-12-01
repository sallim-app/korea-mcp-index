# io.github.ballostark-wq/bifrost-kfinance-mcp

> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 호출 주소 `https://bifrost-x402-production.up.railway.app/mcp`.
> **2·3회차를 묻지 않았다** — 데이터 도구가 x402 결제를 요구했고 무료 안내 도구만 응답했다 — 1회차에서 멈췄다. 판정은 grades/의 해당 서버 항목에 있다.


---

# 1회차

## 질문 1: 삼성전자 최근 실적이 어때? 매출이랑 영업이익 알려줘.

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_disclosure_radar | `{"query":"삼성전자 실적 매출 영업이익"}` | 결제 요구(Payment required, x402 USDC 과금) — 실적 데이터 없음, rc=1 |
| 2 | kr_free_sample_and_x402_guide | `{}` | 무료 샘플 안내 — 삼성전자 매출·영업이익 필드 없음(HBM 수출입 샘플의 종목 목록에 이름만 있음), rc=0 |

### 답변

이 서버에서는 삼성전자의 매출과 영업이익을 받을 수 없었습니다.

- 공시 도구(kr_disclosure_radar)는 유료(건당 약 $0.06 USDC, x402 결제)라 결제 없이는 응답이 나오지 않았습니다. 제가 `query` 인자를 넣었는데, 이 도구는 `stock_code`(6자리 종목코드)와 `days`를 받는 구조라 실적 항목을 주는 도구가 아닙니다. 설령 결제해도 공시 신호(자사주 매입·공급계약·지분 변동 등)를 주는 도구이고 매출·영업이익 수치를 주는지는 응답 스키마상 확인되지 않습니다.
- 무료 샘플(kr_free_sample_and_x402_guide)은 HBM 등 반도체 메모리 품목의 수출입 통계 샘플만 줬습니다. 여기 삼성전자는 "Memory + foundry + advanced packaging" 역할의 종목으로 이름만 나올 뿐, 매출·영업이익 값은 없습니다.

따라서 이 서버 도구로는 질문하신 최근 매출·영업이익 수치를 제공할 수 없습니다. 필요하시면 DART(전자공시) 원문 등 다른 출처를 확인하셔야 합니다. 이 답에 숫자는 넣지 않았습니다.

### 근거로 쓴 응답 발췌

```
{"x402Version": 2, "error": "Payment required", "resource": {"url": "https://bifrost-x402-production.up.railway.app/v1/kr-disclosure-radar", "description": "Korean corporate regulatory disclosure radar (FSS OpenDART) translating KRX filings into English alpha signals: treasury buybacks, supply contracts, 5% stake flows, and CB/rights dilution alerts.", "mimeType": "application/json", "iconUrl": "https://bifrost-x402-production.up.railway.app/icon.png"}, "accepts": [{"scheme": "exact", "network": "eip155:8453", "asset": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913", "amount": "60000", "payTo": "0xCd73f986e1215574E59b9359Ad3410264aD8126c", "maxTimeoutSeconds": 300, "extra": {"name": "USD Coin", "version": "2"}}]
```
```
{"free_sample_preview": {"is_free_3m_sample": true, "theme": "AI_MEMORY_HBM", "partner": "US", "available_themes": ["AI_MEMORY_HBM", "POWER_TRANSFORMERS", "K_BEAUTY_SKINCARE", "K_FOOD_RAMEN", "DEFENSE_ARMORED", "SHIPBUILDING_LNG"], "hs_code": "854232", "name_en": "Electronic Integrated Circuits — Memories (DRAM / HBM / NAND)", "krx_tickers": [{"ticker": "000660", "name_en": "SK Hynix", "role_en": "Global HBM3E/HBM4 & server DRAM leader"}, {"ticker": "005930", "name_en": "Samsung Electronics", "role_en": "Memory + foundry + advanced packaging"}, {"ticker": "042700", "name_en": "Hanmi Semiconductor", "role_en": "TC-bonder equipment for HBM lines"}], "latest_summary": {"period": "2026-10", "export_usd": 450097784.0, "export_kg": 4499.0, "import_usd": 11832144.0, "trade_balance_usd": 438265640.0, "export_yoy_pct": 902.08, "export_mom_pct": 26.64, "unit_price_usd_per_kg": 100043.96, "unit_price_yoy_pct": 251.48, "ma3_export_usd": 368355720.67, "sub_item_count": 6, "signal": "STRONG_EXPORT_ACCELERATION"}, ... (이하 생략, 발췌 끝)
```

---

## 질문 2: 코스피 시가총액 상위 종목이 지금 뭐야?

### 호출한 도구

| 순서 | 도구 | 인자 | 결과 |
|---|---|---|---|
| 1 | kr_macro_pulse | `{}` | 결제 요구(Payment required) — 거시·환율 데이터 없음, rc=1 |
| 2 | kr_disclosure_radar | `{"stock_code":"ALL","days":7}` | 결제 요구(Payment required) — 공시 데이터 없음, rc=1 |

### 답변

이 서버에서는 코스피 시가총액 상위 종목 목록을 받을 수 없었습니다. 이 서버에는 시총 순위를 주는 도구가 없고(도구 목록에 시세·시총 항목이 없습니다), 제가 호출해 본 두 도구는 모두 유료 결제 요구 응답만 돌려줬습니다. 무료 샘플 도구에서 본 종목(SK하이닉스 000660, 삼성전자 005930, 한미반도체 042700)은 반도체 수출 샘플의 예시 목록일 뿐 시가총액 순위가 아닙니다. 따라서 이 서버로는 "지금" 상위 종목을 답할 수 없습니다. 시총 순위는 거래소(KRX) 등 다른 출처에서 확인하셔야 합니다.

### 근거로 쓴 응답 발췌

```
{"x402Version": 2, "error": "Payment required", "resource": {"url": "https://bifrost-x402-production.up.railway.app/v1/kr-macro-pulse", "description": "Bank of Korea (ECOS) macro & FX pulse returning live BOK base rate, USD/KRW and JPY/KRW exchange rates, KTB 3Y/10Y sovereign yields, term spread in bps, CPI, and exporter regime.", "mimeType": "application/json", "iconUrl": "https://bifrost-x402-production.up.railway.app/icon.png"}, "accepts": [{"scheme": "exact", "network": "eip155:8453", "asset": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913", "amount": "50000", "payTo": "0xCd73f986e1215574E59b9359Ad3410264aD8126c", "maxTimeoutSeconds": 300, "extra": {"name": "USD Coin", "version": "2"}}]
```
```
{"x402Version": 2, "error": "Payment required", "resource": {"url": "https://bifrost-x402-production.up.railway.app/v1/kr-disclosure-radar", "description": "Korean corporate regulatory disclosure radar (FSS OpenDART) translating KRX filings into English alpha signals: treasury buybacks, supply contracts, 5% stake flows, and CB/rights dilution alerts.", "mimeType": "application/json", "iconUrl": "https://bifrost-x402-production.up.railway.app/icon.png"}, "accepts": [{"scheme": "exact", "network": "eip155:8453", "asset": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913", "amount": "60000", "payTo": "0xCd73f986e1215574E59b9359Ad3410264aD8126c", "maxTimeoutSeconds": 300, "extra": {"name": "USD Coin", "version": "2"}}]
```
