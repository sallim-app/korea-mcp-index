[![한국어](https://img.shields.io/badge/한국어-README-blue)](README.md) [![English](https://img.shields.io/badge/English-README--en-lightgrey)](README-en.md)

# Korean Data MCP — Measured Index

> We actually connect to every Korean data MCP server, measure it, and publish the numbers.

Other lists tell you a server exists. This one tells you whether it **works right now**. As of 2026-12-20, of 694 addresses probed, 622 were **confirmed live**, 55 **unverified**, and only 17 **confirmed down**. Unverified is not dead — it means we could not confirm it.

> **Web edition** <https://mcp-index.sallim.app> — same numbers, one URL per category and per server. Machine-readable: [index.json](https://mcp-index.sallim.app/index.json) · [llms.txt](https://mcp-index.sallim.app/llms.txt).

| | |
|---|---|
| 비교 가능한 서버 | **507**건 |
| 응답했으나 못 잼(키 필요·규격 이탈) | 35건 |
| 확인 못 함(우리 호출로 확인 실패 — **사망 아님**) | 55건 → [DOWN.md](DOWN.md) |
| 죽음 확인(DNS 미해결·연결 거부·운영자의 운영 종료 공지) | 17건 → [DOWN.md](DOWN.md) |
| 주제 밖(데이터 제공형 아님) | 80건 |
| 설치형(원격 주소 없음) | 배포 확인 **133**건 · 배포판 없음 162건 · 이름을 못 읽어 미측정 27건 |
| **이번 회차 측정 모집단**(위 줄 전부 — 123건은 주소가 없어 두드리지 못했다) | 1142건 — 같은 주소 3건을 합쳐 1139줄로 실린다 |
| **재지 않은 후보**(한 번도 두드리지 않음) | 591건 — 그중 **167건**은 우리 LLM 분류기가 데이터 제공형이라 했다 |
| **후보 전체** | 1733건 |

**Why not ranked** — every probed server missing from the rankings (624) carries a reason (web edition category pages, server pages, and `unranked_reason` in index.json). Unranked is not a verdict — reasons are derived mechanically from probe results and grading records, and our own servers follow the same rule.

| Reason (code) | Count |
|---|---|
| `payment_required` | 5 |
| `credential_required` | 45 |
| `no_tools` | 1 |
| `category_corrected` | 20 |
| `category_not_graded` | 244 |
| `awaiting_round` | 154 |
| `round_skipped` | 3 |
| `off_topic` | 80 |
| `transport_mismatch` | 25 |
| `unverified` | 30 |
| `down` | 17 |

* [왜 만드나](#왜-만드나)
* [한눈에](#한눈에)
* [우리가 지는 항목](#우리가-지는-항목)
* [공공데이터·행정](#공공데이터행정)
* [법령·판례](#법령판례)
* [금융·증시](#금융증시)
* [부동산](#부동산)
* [세금·재정](#세금재정)
* [지도·주소](#지도주소)
* [날씨·환경](#날씨환경)
* [교통·이동](#교통이동)
* [의료·복지](#의료복지)
* [교육·문화](#교육문화)
* [커머스·생활](#커머스생활)
* [미디어·뉴스](#미디어뉴스)
* [핀테크·인증](#핀테크인증)
* [디렉토리·개발자도구](#디렉토리개발자도구)
* [기타](#기타)
* [표기](#표기)
* [측정 못 함](#측정-못-함)
* [우리 목록에 넣으려면](#우리-목록에-넣으려면)
* [고쳤다면 다시 잰다](#고쳤다면-다시-잰다)
* [어떻게 재나](#어떻게-재나)
* [믿으면 안 되는 부분](#믿으면-안-되는-부분)
* [신뢰 규약 — 무엇을 재는지 먼저 말한다](PROTOCOL.md)

## 왜 만드나

**AI가 좋은 MCP를 못 찾는다.** 한국 MCP 스토어들은 대부분 AI가 읽을 수 없다 — 화면을 JS로 그리거나(가져가면 빈 껍데기), robots로 AI 크롤러를 막는다. 정작 MCP는 AI가 쓰라고 만든 것인데.

그래서 이 목록은 **AI가 읽을 수 있게** 만든다. JS도 로그인도 차단도 없는 마크다운과 JSON이다. 그리고 **있다고 말하지 않고 두드려 본다** — 등록은 가동의 증거가 아니다.

**우리 것만 싣지 않는다.** 남의 MCP가 더 나으면 더 낫다고 쓴다. 이 목록의 운영자(🏠 표시)도 같은 표에서 같은 잣대로 잰다.

**그리고 그 표를 설계한 것도 우리다**. 원자료를 다 공개해도 이 편향은 안 없어진다 — 축을 하나 넣고 빼는 것만으로 등수는 바뀌고, 그 선택권을 쥔 쪽이 순위에 자기 제품을 올린 쪽이다. 그래서 이 문장을 각주가 아니라 소유 공시 바로 옆에 둔다. 무엇을 재기로 했는지는 결과를 보기 전에 [신뢰 규약](PROTOCOL.md)에 고정해 두었고, 바꾼 이력도 전부 거기 있다 — **최초 고정 뒤 17번 바꿨다**(개정 이력 표의 행 수, 결과를 본 뒤 순위 방식을 바꾼 2026-08-19 개정 포함).

## 한눈에

분야마다 1위 하나씩. 아래 각 분야의 채점 결과와 **같은 값에서 나온다** — 여기와 본문이 어긋날 수 없다.

| 분야 | 1위 | 사실오류 | 왜 이것이 1위인가 |
|---|---|---|---|
| [공공데이터·행정](#공공데이터행정) | [com.datawatongchal/korea-data](https://github.com/datawatongchal/korea-data-mcp) | 1건 | 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(54→55, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 인구 질문에는 KOSIS 원표를 명시한 시계열·연령 구조와 정의 단서까지 붙여 이 묶음에서 가장 완결된 답을 준다. |
| [법령·판례](#법령판례) | [io.github.chrisryugj/korean-law-mcp](https://github.com/chrisryugj/korean-law-mcp) | 0건 | 법령·시행령 원문을 판본(현행·시행예정)과 함께 정확히 돌려주는 범용 법령 서버이고, 개정이 겹친 시기의 판본 구분은 이 묶음에서 가장 정확했습니다. |
| [금융·증시](#금융증시) | [space.finquest/finquest](https://github.com/finquest-kr/korea-stock-mcp) | 1건 | 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(32→34, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 DART 정기보고서 기반 분기 실적과 금융위 시세 기반 시가총액 순위를 둘 다 정확히 주는, 이번 묶음에서 두 질문 모두에 제대로 답한 유일한… |
| [부동산](#부동산) | [com.auction-radar/auction-radar](https://github.com/auction-radar/auction-radar-mcp) | 0건 | 서울 아파트 중 유찰 많은 경매 물건을 찾는 데는 이 묶음에서 가장 직접적이다 — 유찰 하한 필터, 조건 일치 총수 공시, 물건별 권리 위험 사유가 함께 나온다. |
| [커머스·생활](#커머스생활) | [kr.marginauto.calendar/stays](https://calendar.marginauto.kr/api/ai/) | 0건 | 마진맥스가 파는 펜션·풀빌라의 날짜별 실시간 재고·총액·결제 링크까지 주는 서버로, '이 날 예약되나'에는 이 묶음에서 가장 직접적인 답을 낸다. 판매 순위는 없고 숙소 유형은 사실상 펜션 위주다. |

종합 1등은 없다. 가중치를 우리가 정하면 우리가 상위권인 이 표에서 그 설계를 반박할 방법이 없기 때문이다. 순위는 분야 안에서만 매긴다.

## 우리가 지는 항목

**유리한 축만 재면 그 순위는 판정이 아니라 광고지다.** 원격 MCP인 우리가 불리한 축을 같이 잰다 — 무엇을 잴지는 결과를 보기 전에 [신뢰 규약](PROTOCOL.md)에 고정했고, 여기서 뺄 수 없게 회귀 테스트로 묶어 두었다.

| 축 | 이 목록 전체 | 운영자(🏠) |
|---|---|---|
| 셀프호스팅 | 배포판 확인 172건 · 소스만 750건 · 미확인 217건 | **소스만** 2건 — 그리고 클론해도 답이 안 나온다 · **소스 비공개 1건**(korea-stay) — 이 축에서 우리가 제일 나쁘다 |
| 오픈소스 | MIT 620건, Apache-2.0 28건, AGPL-3.0 3건, ISC 1건, MPL-2.0 1건, MIT-0 1건, CC0-1.0 1건 · 라이선스 확인 못 함 484건 | MIT — **이 축에서는 우리가 지지 않는다**. 단 korea-stay는 저장소가 없어 라이선스도 없다 |
| 무료 한도 | `/health`로 도구 수를 공시한 서버 1건 | 그 1건이 우리다 — 도구 57종 중 **10종 유료** |

* **셀프호스팅은 우리가 제일 나쁘다.** 우리 저장소는 MIT로 열려 있지만 도구들이 우리 비공개 데이터 API를 부르므로 [클론해서 띄우면 거의 다 실패한다](https://github.com/sallim-app/korea-realty) — 우리 README가 먼저 적어 둔 것이고, 여기서도 적는다. 축의 값(`source_only`)보다 실질이 나쁘다
* **`소스만`은 “띄우면 같은 답이 나온다”가 아니다.** 코드가 공개돼 있다는 뜻일 뿐이고, 남의 서버도 우리처럼 자기 데이터에 묶여 있을 수 있다 — 그건 우리가 재지 않았다
* **`라이선스 확인 못 함`을 “오픈소스 아님”으로 읽지 말라.** 저장소가 비공개거나 지워졌거나 이름이 바뀐 것도 여기 들어온다. 다만 **공개 저장소인데 라이선스 파일이 없는 것**은 기본값이 저작권 전부 유보라 실제로 가져다 쓸 수 없다
* **유료 공시가 1건뿐인 것은 나머지가 무료라는 뜻이 아니다.** 밖에서는 판정할 수 없다. 그리고 이 축은 `/health` 응답에 무료·유료 도구 수를 싣는 형식(우리 서버가 쓰는 형식)만 센다 — 도구 설명의 단가·결제 요구(x402)·“Pro 전용” 같은 다른 방식의 공시는 세지 않는다. 그래서 지금 이 칸에 보이는 쪽이 우리뿐이다

축이 모자란다고 보면 다른 가중치로 직접 재계산할 수 있다 — [axes.csv](axes.csv)가 서버 1행 × 축 1열이고, `python3 recompute.py --weights tool_count=1,warm_ms=-0.01`이 그 계산기다. **그 결과는 우리 순위가 아니다** — 지표로 줄 세우는 방식은 우리가 실측으로 폐기했다([JUDGING.md](JUDGING.md)).

## 공공데이터·행정

> 두 질문에 실제로 값을 낸 곳은 소수였다 — 인구 추이는 datawatongchal이 가장 완결되게, 공공데이터포털의 대기질 자료 위치는 datagokr-dev와 kloud80이 접근 조건까지 붙여 정확히 답했고, 두 질문을 모두 덮은 서버는 없었다. 갈린 지점은 출처의 성격을 밝히느냐(kloud80의 추계 대 실측)와 질의를 인자로 쪼개는 설계가 회차마다 결과를 흔드느냐(korea-stats-mcp)였다.

<sub>위 총평의 서버 수는 **분야 교정 전** 기준이다 — 이 분야에서 7건이 아래 「분야 교정」으로 빠졌다.</sub>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [com.datawatongchal/korea-data](https://github.com/datawatongchal/korea-data-mcp) | 55 | 17 | 15 | 100% | 100% | 1 |
| [dev.datagokr/datagokr](https://github.com/datagokr-dev/datagokr)<br><sub>Previously listed as `datagokr-dev/datagokr` → `dev.datagokr/datagokr` — same server; the rank was earned under the old name</sub> | 6 | 191 | 450 | 100% | 100% | 0 |
| [kloud80/datagokr-mcp](https://github.com/kloud80/datagokr-mcp) | 6 | 35 | 32 | 100% | 100% | 2 |

1. **datawatongchal/korea-data** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(54→55, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 인구 질문에는 KOSIS 원표를 명시한 시계열·연령 구조와 정의 단서까지 붙여 이 묶음에서 가장 완결된 답을 준다. 조달·공시·상권·수출입 등 다분야 공공데이터 서버지만 환경·대기 분야는 없어 공공데이터포털 데이터셋 안내 용도로는 쓸 수 없다.
2. **datagokr/datagokr** — 공공데이터포털 카탈로그를 정직하게 안내하는 서버다. '어디서 어떻게 받나'에는 접근 방식(파일 무인증·API 활용신청)까지 정확히 답하지만, 외부 링크 자료나 값 자체가 필요한 질문(서울 인구 추이)에는 수치를 주지 못하므로 데이터 위치 찾기 용도로 쓰기에 알맞다.
3. **kloud80/datagokr-mcp** — 공공데이터포털 데이터셋을 실호출로 검증한 접근 조건·한도·결측 규칙까지 붙여 주는 점이 강해서 '어디서 어떻게 받나'에는 이 묶음에서 가장 실무적인 답을 준다. 반면 값은 열마다 표본 몇 개뿐이라 추이 질문에 쓰면 추계 파일의 샘플을 실측처럼 읽을 위험이 있다.
4. **Dayoooun/korea-stats-mcp** — KOSIS 통계를 정확한 출처(표 ID)와 함께 주는 서버이고, 받아 온 값은 다른 서버와 대조해 맞았다. 다만 지역이 붙은 질의를 인자로 쪼개지 못하면 실패하므로 결과가 들쭉날쭉하고, 공공데이터포털 안내 용도로는 쓸 수 없다.
5. **hike-lab/public-data-lens** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 공공데이터 카탈로그의 메타데이터를 정확히 돌려주지만, 일반 낱말 검색에서 대표 데이터셋이 상위에 안 올라오는 경우가 있어 '어디서 받나'의 1순위 답으로는 불안하다. 데이터셋 비교·구조 확인 같은 카탈로그 분석 용도에 더 맞다.
6. **star365/data** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 자체 적재한 지역 데이터와 data.go.kr 카탈로그 검색을 함께 주지만, 이 두 질문에서 적재 데이터는 쓸모가 없었고 카탈로그 검색도 대표 데이터셋을 놓치는 일이 잦았다. 공공데이터 위치 안내용으로는 datagokr 계열 서버보다 덜 믿을 만하다.
7. **lazymac2x/govdata-korea** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 지역별 인구·환율·공휴일 같은 정적 참조값을 빠르게 주는 소형 서버이며 추이나 데이터 위치 안내는 못 한다. 인구값의 기준 시점이 KOSIS 연간값과 맞지 않아 보이므로 정밀한 수치 근거로 쓰기 전에 원천 대조가 필요하다.
8. **pipeworx-io/seoul-data** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(52→9, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 서울 열린데이터광장 패스스루와 자치구 실시간 대기질을 키 없이 샘플(5행·5개 구)로 주며, 확인한 값은 정확했다. 다만 서비스명을 알아야 쓸 수 있고 샘플 상한 때문에 시계열·전체 집계 질문에는 쓰기 어려우며, 키 상태 표시와 라우터 판정이 실제 동작과 어긋나 탐색 단계에서 길을 잃기 쉽다.
9. **kgu25kkwak/JOBWAY-API-MCP** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 공공채용 스냅샷(2025-12-31·2023-09-01 시점)·충남/전국 고용 통계·공주시 버스를 묶은 지역 특화 서버로, 시점·범위 공시가 정직하다. 서울 인구나 대기질 같은 전국 공공데이터 질문에는 답이 없고 공주·충남 고용·교통을 볼 때 쓸 서버다.
10. **jimin/korea-public-data** — jimin 공공데이터는 공공데이터포털의 화학물질 규제 자료·반려동물 병원 인허가·공휴일 계산을 옮겨 둔 서버라, 인구 통계나 대기질 데이터셋 안내에는 쓸 수 없다. 출처·라이선스·수집 시각을 자세히 공시하고 범위 밖 질문을 지어내지 않는 점은 믿을 만하지만, 공공데이터·행정 분야에서는 범위가 화학물질·반려동물로 좁다.
11. **jaryo/korean-companies** — 자료(Jaryo)는 금융위 기업기본정보·나라장터·국민연금 사업장·국세청 사업자 상태·DART 등 공공기록으로 한국 기업을 검증·조회하는 서버라, 인구 통계나 대기질 데이터셋 안내에는 쓸 수 없다. 출처별 라이선스·재배포 상태·수집 주기를 키 없이 공시하는 점은 좋지만 기업 검색(search_companies)은 무료 키가 있어야 한다.
12. **k-data/public-data** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(7→8, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 알잘 공공데이터는 휴양림·휴게소·박물관·도서관·쓰레기봉투 가격·공공 체육시설처럼 지자체 공공데이터를 생활 정보로 정리한 서버라, 인구 통계나 대기질 데이터셋 안내에는 쓸 수 없다. 범위 밖 질문을 지어내지 않고 거절하는 점은 좋지만, 공공데이터·행정 분야 안에서도 생활 시설 정보로 범위가 좁다.
13. **hollobit/assembly-api-mcp** — 국회 의원·의안·표결·청원 등 국회 공개 API를 다루는 서버라 인구·대기질 같은 일반 공공데이터 질문에는 답이 없고, 정직하게 거절했다. 국회 자료 조회 용도로 좁게 볼 서버이며 1회차에 시간 초과·502가 있어 응답 안정성은 다소 흔들린다.
14. **hjsh200219/korea-public-data-mcp** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다(2026-11-03 채점). 그 뒤 도구 수가 바뀌었다(19→20, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 법령·관세·DART·조달·관광·의약 등 여러 공공 API를 묶은 서버지만 인구 통계와 공공데이터포털 카탈로그는 다루지 않는다. 이 두 질문 같은 범용 공공데이터 탐색 용도로는 쓸 수 없다.
15. **boim/vendors** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다(2026-11-03 채점). 그 뒤 도구 수가 바뀌었다(6→5, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 조달청 나라장터 납품 실적·국세청 사업자 상태로 만든 업체 카드와 공공 입찰공고·상가 데이터를 찾는 서버로, 출처·기준일 표기가 충실하다. 인구·대기질 같은 일반 공공 통계 질문에는 답이 없고 공공조달 업체·입찰을 찾을 때 쓸 서버다.
16. **pipeworx-io/korea-tenders** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(53→10, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 이 주소는 Pipeworx 범용 게이트웨이에 공공조달(나라장터) 팩을 얹은 것이라 인구·대기질 질문에는 답이 없고, 정직하게 거절한다. 조달 공고 검색 용도로만 볼 서버이며, 라우터가 자기 카탈로그의 한국 도구를 못 찾는 일이 있어 한국어 질의에는 탐색 결과를 그대로 믿기 어렵다.
18. **donghyeon01/kr-public-mcp** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 나라장터 입찰공고·사전규격·낙찰 이력 전용 서버로(사전규격·낙찰 집계·알림은 Pro 전용), 인구·대기질 같은 일반 공공 통계에는 답이 없다. 공공조달 입찰을 찾는 용도로만 고를 서버다.
19. **bluebutton/platform** — 블루버튼은 공공·기업 입찰과 지원사업 공고를 모아 보여 주는 AX 플랫폼 서버라, 인구 통계나 대기질 데이터셋 위치 같은 일반 공공데이터 질문에는 답할 데이터가 없다. 공고 검색 용도로 쓸 때는 search_projects가 모르는 인자를 조용히 무시해 필터 없는 전체 목록을 검색 결과처럼 돌려준다는 점을 알고 써야 한다.

<sub>**빠진 등수** — 지난 채점 회차의 17위 bid/bid-conditions(이번 주 가동 확인 못 함([DOWN.md](DOWN.md))) · 20위 SongT-50/korean-public-data-mcp(이번 주 가동 확인 못 함([DOWN.md](DOWN.md))). 순위는 매월 첫 화요일(14:00 KST)에만 다시 매기므로 그때까지 번호는 그대로 둔다 — 빈자리를 위로 당기면 재채점 없이 등수가 오른 것처럼 보인다.</sub>

<sub>순위는 **실제로 물어본 결과**다 — 같은 질문을 각 서버에 던지고 답변을 채점했다. 서버당 **3회** 물어 재현성까지 채점했다. 질문·호출기록·답변은 [answers/](answers)에, 채점은 [grades/](grades)에, 기준은 [JUDGING.md](JUDGING.md)에 있다.</sub>

<details><summary>채점됨 — 4위 이하 15건</summary>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [Dayoooun/korea-stats-mcp](https://github.com/Dayoooun/korea-stats-mcp) | 14 | 53 | 69 | 100% | 0% | 0 |
| [hike-lab/public-data-lens](https://github.com/haklaekim/public-data-lens)<br><sub>카탈로그형 — 값이 아니라 데이터셋 위치를 준다</sub><br><sub>Previously listed as `haklaekim/public-data-lens` → `hike-lab/public-data-lens` — same server; the rank was earned under the old name</sub> | 9 | 29 | 39 | 100% | 100% | 1 |
| [site.star365/data](https://data.star365.site/) | 10 | 127 | 114 | 100% | 100% | 1 |
| [io.github.lazymac2x/govdata-korea](https://github.com/lazymac2x/govdata-korea-api) | 6 | 63 | 67 | 100% | 0% | 1 |
| [io.github.pipeworx-io/seoul-data](https://github.com/pipeworx-io/mcp-seoul-data) | 9 | 33 | 46 | 100% | 100% | 0 |
| [kgu25kkwak/JOBWAY-API-MCP](https://github.com/kgu25kkwak/JOBWAY-API-MCP) | 7 | 46 | **614** | 100% | 100% | 1 |
| [kr.io.jimin/korea-public-data](https://jimin.io.kr) | 16 | 44 | 46 | 100% | 100% | 0 |
| [org.jaryo/korean-companies](https://github.com/windmarks74/jaryo-mcp) | 7 | 100 | 270 | 100% | 100% | 1 |
| [kr.aljal.k-data/public-data](https://k-data.aljal.kr) | 8 | 32 | 42 | 100% | 100% | 0 |
| [hollobit/assembly-api-mcp](https://github.com/hollobit/assembly-api-mcp) | 11 | 168 | 181 | 100% | 0% | 0 |
| [hjsh200219/korea-public-data-mcp](https://github.com/hjsh200219/korea-public-data-mcp) | 20 | 527 | 579 | 100% | 100% | 0 |
| [io.boim/vendors](https://github.com/kikiyop1101/boim-mcp) | 5 | 106 | 78 | 100% | 100% | 0 |
| [io.github.pipeworx-io/korea-tenders](https://github.com/pipeworx-io/mcp-korea-tenders) | 10 | 60 | 37 | 100% | 100% | 0 |
| [io.github.donghyeon01/kr-public-mcp](https://github.com/donghyeon01/kr-public-mcp) | 5 | 53 | 54 | 100% | 0% | 0 |
| [kr.bluebutton/platform](https://bluebutton.kr/developers/mcp) | 8 | 51 | 51 | 100% | 100% | 0 |

</details>

<details><summary>채점하지 않은 45건</summary>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [app.apick/business](https://github.com/lead788/apick-mcp) | 461 | 363 | 511 | 100% | 100% | — |
| [ai.kport/kport](https://kport.ai) | 81 | 64 | 62 | 100% | 100% | — |
| [dev.koreaapi/korea-toolkit](https://github.com/Son-hub-claude/korea-toolkit-mcp) | 32 | 179 | 176 | 100% | 100% | — |
| [app.apick/business-search](https://github.com/lead788/apick-mcp-servers) | 26 | 64 | 72 | 100% | 100% | — |
| [app.apick/business-lookup](https://github.com/lead788/apick-mcp-servers) | 14 | 38 | 42 | 100% | 100% | — |
| [changgi/archive-bm-tools](https://github.com/changgi/archive-bm-tools) | 13 | 145 | **606** | 100% | 100% | — |
| [changgi/korea-archive-mcp](https://github.com/changgi/korea-archive-mcp) | 10 | 666 | 947 | 100% | 0% | — |
| [cloud.itda/itda](https://itda.cloud) | 9 | 44 | 43 | 100% | 100% | — |
| [com.oneulsanji/madang](https://oneulsanji.com/developers/mcp) | 8 | 48 | 60 | 100% | 100% | — |
| [io.github.ChloePark85/kr-groundtruth](https://kr-groundtruth-mcp.vercel.app) | 8 | 240 | 371 | 100% | 100% | — |
| [io.github.pipeworx-io/kosis-kr](https://github.com/pipeworx-io/mcp-kosis-kr) | 8 | 43 | 79 | 100% | 100% | — |
| [com.unicupcompany/jiwon-biseo](https://github.com/qorud02/jiwon-mcp) | 7 | 145 | 155 | 100% | 100% | — |
| [io.github.pipeworx-io/kr-ftc-actions](https://github.com/pipeworx-io/mcp-kr-ftc-actions) | 7 | 25 | 37 | 100% | 100% | — |
| [io.github.pipeworx-io/kr-pipc-actions](https://github.com/pipeworx-io/mcp-kr-pipc-actions) | 7 | 40 | 54 | 100% | 100% | — |
| [com.mybenefitradar/benefits](https://mybenefitradar.com) | 4 | 43 | 95 | 100% | 100% | — |
| [io.github.ai-x-flop/jiwongeumcheck](https://github.com/ai-x-flop/ai-x-flop.github.io) | 4 | 49 | 50 | 100% | 100% | — |
| [app.apick/korea-utilities](https://github.com/lead788/apick-mcp-servers) | 3 | 31 | 28 | 100% | 100% | — |
| [kr.ai.staff/hyetaekkok](https://staff.ai.kr/tools/support-programs) | 3 | 439 | 87 | 100% | 100% | — |
| [app.apick/public-bidding](https://github.com/lead788/apick-mcp-servers) | 2 | 27 | 32 | 100% | 100% | — |
| [com.gujo-ai/kds](https://gujo-ai.com) | 2 | 114 | 74 | 100% | 100% | — |
| [io.github.daewon9502-dev/bid-package-check](https://bid-package-check.daewon9502389109.chatgpt.site) | 2 | 42 | 65 | 100% | 100% | — |
| [app.apick/biz-detail](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 26 | 100% | 100% | — |
| [app.apick/biz-search](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 32 | 100% | 100% | — |
| [app.apick/biz-search-closed](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 30 | 100% | 100% | — |
| [app.apick/biz-search-fresh](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 31 | 100% | 100% | — |
| [app.apick/biz-search-procurement](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 32 | 100% | 100% | — |
| [app.apick/biz-search-region](https://github.com/lead788/apick-mcp-servers) | 1 | 36 | 32 | 100% | 100% | — |
| [app.apick/biz-search-stats](https://github.com/lead788/apick-mcp-servers) | 1 | 31 | 33 | 100% | 100% | — |
| [app.apick/debarred-company](https://github.com/lead788/apick-mcp-servers) | 1 | 39 | 41 | 100% | 100% | — |
| [app.apick/ecommerce-registration](https://github.com/lead788/apick-mcp-servers) | 1 | 37 | 48 | 100% | 100% | — |
| [app.apick/get-employment-insurance-burden](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 40 | 100% | 100% | — |
| [app.apick/get-gov-bundle](https://github.com/lead788/apick-mcp-servers) | 1 | 35 | 32 | 100% | 100% | — |
| [app.apick/get-gwangju-water-bill](https://github.com/lead788/apick-mcp-servers) | 1 | 36 | 51 | 100% | 100% | — |
| [app.apick/get-license-bundle](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 33 | 100% | 100% | — |
| [app.apick/get-passport-history](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 31 | 100% | 100% | — |
| [app.apick/get-passport-status](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 44 | 100% | 100% | — |
| [app.apick/get-pccc](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 33 | 100% | 100% | — |
| [app.apick/holiday-info](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 29 | 100% | 100% | — |
| [app.apick/registry-corporate](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 31 | 100% | 100% | — |
| [app.apick/registry-corporate-search](https://github.com/lead788/apick-mcp-servers) | 1 | 35 | 31 | 100% | 100% | — |
| [app.apick/req-gov-bundle](https://github.com/lead788/apick-mcp-servers) | 1 | 37 | 56 | 100% | 100% | — |
| [app.apick/req-gwangju-water-bill](https://github.com/lead788/apick-mcp-servers) | 1 | 35 | 32 | 100% | 100% | — |
| [app.apick/req-passport-history](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 32 | 100% | 100% | — |
| [app.apick/req-passport-status](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 33 | 100% | 100% | — |
| [app.apick/venture-biz-info](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 32 | 100% | 100% | — |

</details>

**분야 교정 7건** — 이 분야 검색어에 걸려 수집됐지만 **불러 보니 다른 것을 하는** 서버다. 남의 분야 질문으로 매긴 등수는 그 서버를 잰 값이 아니라서 순위에서 뺐다. 지우지는 않는다 — 찾는 사람이 있다.

| 서버 | 실제 분야 | 채점자가 확인한 것 |
|---|---|---|
| [app.apick/all](https://github.com/lead788/apick-mcp) | 기타 | “도구 115종이 계좌·신분증 진위확인, OCR, 웹검색, 영상·문서 변환 같은 유료 범용 API이고 인구 통계나 공공데이터포털 목록을 다루는 도구는 없다…” |
| [bhyunco/korea-holiday-mcp](https://github.com/bhyunco/korea-holiday-mcp) | 커머스·생활 | “도구 6종이 모두 공휴일 확인·연휴·영업일 계산이라 일상 일정 계산용이며 공공데이터 조회 도구가 없다.” |
| [com.easykmarket.vote/votebox-law](https://vote.easykmarket.com/developers) | 법령·판례 | “도구가 법령 조문 원문·의결정족수·전자투표 근거 조문·가결 판정으로 이뤄진 단체 의결 법령 서버다.” |
| [com.thequokkacompany/korea-tools](https://github.com/Rookie0031/korea-tools-mcp) | 커머스·생활 | “공공데이터를 조회하는 도구는 하나도 없다.” |
| [io.github.pipeworx-io/ecos-kr](https://github.com/pipeworx-io/mcp-ecos-kr) | 금융·증시 | “이 팩의 고유 도구 네 개가 모두 한국은행 ECOS 경제통계(통화·환율·금리·물가·GDP) 조회라 공공데이터·행정보다 금융·증시 분야의 서버다.” |
| [kr.eocpa/mydart](https://github.com/taesueocpa/mydart-mcp) | 금융·증시 | “도구 전부가 DART 전자공시의 기업 공시·재무제표·감사보고서 조회라 공공데이터·행정이 아니라 금융·증시 분야의 서버다.” |
| [kr.ibtcc/competition-ratio](https://github.com/jojunho74/hometest) | 기타 | “도구가 공기업 채용 경쟁률·채용 일정·공고와 어학 점수 환산이라 행정 데이터 조회가 아니라 취업 준비 도구다.” |

## 법령·판례

> 두 질문 모두 실제로 잘 답한 곳은 io.github.chrisryugj/korean-law-mcp였고, on-geungeo·lifelaw도 조문 원문은 정확했습니다. 갈린 것은 개정이 몰린 시기의 '지금 기준' 판단으로, 여러 서버가 공포 후 시행 전인 항(도로교통법 제148조의2 제7항, 2026-12-03 시행)을 현행 시행일 표시 아래 섞어 주어 답변 모델이 그대로 옮겼습니다.

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [io.github.chrisryugj/korean-law-mcp](https://github.com/chrisryugj/korean-law-mcp) | 10 | 151 | 46 | 100% | 100% | 0 |
| [io.github.on-munseo/on-geungeo](https://github.com/on-munseo/on-geungeo) | 16 | 17 | 18 | 100% | 100% | 1 |
| [kr.lifelaw/kr-law](https://mcp.lifelaw.kr/) | 24 | 55 | 60 | 100% | 100% | 3 |

1. **chrisryugj/korean-law-mcp** — 법령·시행령 원문을 판본(현행·시행예정)과 함께 정확히 돌려주는 범용 법령 서버이고, 개정이 겹친 시기의 판본 구분은 이 묶음에서 가장 정확했습니다. 다만 MST로 조문을 부를 때 기본값이 시행예정본이라 '지금' 질문에는 efYd를 붙여야 현행이 나오며, 그걸 모르는 클라이언트는 미시행 조문을 받게 됩니다.
2. **on-munseo/on-geungeo** — 조문 검색과 원문 조회가 정밀하고 출처·확인 시각을 매번 공시하는 법령 서버로, 질문 1은 이 묶음에서 가장 넓고 정확했습니다. 다만 '이 글은 현행'이라고 표시한 본문에 2026-12-03 시행분을 섞고 2027-04-14 개정만 공시해, 개정이 몰린 시기에는 시행일 표시를 그대로 믿기 어렵습니다.
3. **lifelaw/kr-law** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(21→24, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 조문 원문을 빠르고 안정적으로 주는 범용 법령 서버로, 두 질문 모두 세 번 다 충실히 답했습니다. 다만 공포 후 시행 전인 항을 시행일 공시 없이 현행 조문에 섞어 주므로, 개정이 몰린 시기의 '지금 기준' 질문에는 시행일을 따로 확인해야 합니다.
5. **sallim/contract-compass** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 app.sallim/contract-compass는 공공계약(국가계약법·지방계약법)과 세법 114개 법령만 담은 좁은 범위의 서버로, 그 안의 질문에는 법률 위임 근거와 시행령 원문을 정확히 묶어 답한다. 도로교통법 같은 범위 밖 법령은 못 본다고 분명히 거절하므로, 공공계약 실무용으로는 쓸 만하고 범용 법령 검색용으로는 맞지 않는다.
7. **koreanics/korea-law-acts-and-bills** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 현행 조문을 공포일·시행일과 출처 URL이 붙은 영문 번역으로 정확히 돌려주는 서버이며, 재호출한 조문 본문은 법제처 현행본과 일치했다. 다만 비공식 영문 번역이라 한국어 법률용어로 되옮길 때 오역(수의계약→협상계약)과 수치 혼동이 생기기 쉽고 검색도 영어 질의가 필요해, 한국어 사용자가 형량·금액을 그대로 옮겨 쓰기에는 원문 대조가 필요하다.
8. **aefact/aefact** — 법령의 현행 판본·시행 예정일·개정이유와 기준금리 같은 공공 사실을 확인하는 팩트체크 서버이며, 법령 조문 본문은 담지 않습니다. 이 범위 안의 값(시행일·공포번호)은 정확했지만 '무엇이 허용되나·형량이 얼마냐' 같은 조문 내용 질문에는 쓸 수 없습니다.
9. **Choihello/startup-law-mcp** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 이 서버는 창업 관련 법령과 K-Startup 지원사업을 다루는 도구라 국가계약법·도로교통법 질문에는 맞지 않으며, 창업 세액감면이나 지원사업 자격 같은 질문에 쓸 서버다.

<sub>**빠진 등수** — 지난 채점 회차의 4위 mumulbo/korean-law(이번 주 가동 확인 못 함([DOWN.md](DOWN.md))) · 6위 leejaejeon/beobi-daneun-got(이번 주 가동 확인 못 함([DOWN.md](DOWN.md))). 순위는 매월 첫 화요일(14:00 KST)에만 다시 매기므로 그때까지 번호는 그대로 둔다 — 빈자리를 위로 당기면 재채점 없이 등수가 오른 것처럼 보인다.</sub>

<sub>순위는 **실제로 물어본 결과**다 — 같은 질문을 각 서버에 던지고 답변을 채점했다. 서버당 **3회** 물어 재현성까지 채점했다. 질문·호출기록·답변은 [answers/](answers)에, 채점은 [grades/](grades)에, 기준은 [JUDGING.md](JUDGING.md)에 있다.</sub>

<details><summary>채점됨 — 4위 이하 4건</summary>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [app.sallim/contract-compass](https://github.com/sallim-app/contract-compass) 🏠 | 11 | 56 | 50 | 100% | 100% | 0 |
| [com.koreanics/korea-law-acts-and-bills](https://koreanics.com/mcp-server/) | 7 | 301 | 416 | 100% | 100% | 4 |
| [site.aefact/aefact](https://github.com/cizion/aefact-mcp) | 14 | 271 | 254 | 100% | 100% | 0 |
| [Choihello/startup-law-mcp](https://github.com/Choihello/startup-law-mcp)<br><sub>창업 법령 조문과 K-Startup 창업지원사업 전용 — 일반 법령 질문은 범위 밖</sub> | 13 | 175 | 164 | 100% | 0% | 0 |

</details>

<details><summary>채점하지 않은 8건</summary>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [scvcoder/korean-law-alio-mcp](https://github.com/scvcoder/korean-law-alio-mcp) | 125 | 307 | 333 | 76% | 0% | — |
| [taip-tech/tax2ai-mcp](https://github.com/taip-tech/tax2ai-mcp) | 35 | 344 | 123 | 100% | 100% | — |
| [io.github.peter120525-cmd/lawmadi-os](https://lawmadi.com) | 19 | 260 | 276 | 100% | 0% | — |
| [io.github.manokorea162-collab/agent-hub](https://github.com/manokorea162-collab/cursorai-agent-hub) | 15 | 24 | 22 | 100% | 100% | — |
| [archi.den/den_archi_mcp](https://github.com/odd-Innocent/den_archi_mcp) | 13 | 50 | 54 | 100% | 100% | — |
| [io.github.ssc-lexdev/lawroute](https://github.com/ssc-lexdev/lawroute) | 12 | 212 | 73 | 100% | 75% | — |
| [io.github.pipeworx-io/kr-law](https://github.com/pipeworx-io/mcp-kr-law) | 8 | 37 | 33 | 100% | 100% | — |
| [kr.ai.patrol/yangsik-law](https://github.com/patrol-jev/yangsik-law-mcp) | 1 | 35 | 51 | 100% | 100% | — |

</details>

## 금융·증시

> 이번 회차에 두 질문에 모두 제대로 답한 곳은 DART 분기 실적과 시세 기반 시총 순위를 함께 가진 finquest뿐이었고, kr-equities·dart-kr(시총)와 aikstockdata·datasinking(실적)은 한쪽 질문만 잘 답했다. 갈린 지점은 데이터 유무보다 접근 경로였다 — aikstockdata는 시총 순위 기능이 있는데도 도구 설명이 그 길을 드러내지 않아 세 번 다 놓쳤고, dart-kr는 회사명을 DART 고유번호로 바꾸는 길이…

<sub>위 총평의 서버 수는 **분야 교정 전** 기준이다 — 이 분야에서 3건이 아래 「분야 교정」으로 빠졌다.</sub>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [space.finquest/finquest](https://github.com/finquest-kr/korea-stock-mcp) | 34 | 142 | 121 | 100% | 100% | 1 |
| [io.github.pipeworx-io/kr-equities](https://github.com/pipeworx-io/mcp-kr-equities) | 11 | 41 | 43 | 100% | 100% | 0 |
| [kr.maedong/maedong](https://maedong.kr) | 6 | 308 | 312 | 100% | 100% | 1 |

1. **finquest/finquest** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(32→34, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 DART 정기보고서 기반 분기 실적과 금융위 시세 기반 시가총액 순위를 둘 다 정확히 주는, 이번 묶음에서 두 질문 모두에 제대로 답한 유일한 서버다. 시세는 전 영업일 종가 기준이라 장중 실시간 용도는 아니지만, 국내 상장사 실적·밸류에이션 조회용으로 쓸 만하다.
2. **pipeworx-io/kr-equities** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(54→11, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 코스피·코스닥 장중 시세와 시총 순위를 묻는 용도에는 한 번의 호출로 정확한 답이 나와 쓸 만하다. 국내 기업 실적(매출·영업이익)은 이 게이트웨이로 얻을 수 없어 공시 재무가 필요한 질문에는 다른 서버를 붙여야 한다.
3. **maedong/maedong** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 국내 증시 스크리너 목록(시가총액 상위·거래대금·저PER 등)과 그 성과를 주는 서버라 시가총액 상위 같은 시장 질문에는 바로 쓸 만하다. 개별 기업 재무 실적은 다루지 않고, 필요한 목록이 slug 뒤에 있어 모델이 한 번 더 찾아야 한다.
4. **aikstockdata/mcp** — 삼성전자 실적처럼 한 종목의 공시 재무를 묻는 용도에는 누적·연결 여부와 기준일을 스스로 공시해 믿고 쓸 만하다. 시세는 T+1 확정 종가라 '지금' 장중 값을 원하는 용도에는 맞지 않고, 시총 순위는 list_stocks(filter='all')로 나오지만 도구 설명이 그 길을 드러내지 않아 클라이언트가 놓치기 쉽다.
5. **pipeworx-io/dart-kr** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(53→10, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 DART 재무 도구 자체는 고유번호만 알면 원천 값을 주지만, 회사명→고유번호 변환이 안 되고 분기 값의 기간 정의가 빠져 있어 '삼성전자 실적' 같은 평범한 질문에서 세 번 중 두 번 실패했다.
6. **heubme2020/datasinking** — DART 정기보고서 원문을 절 단위로 그대로 주므로 공시 재무 수치를 원문 그대로 확인하는 용도에는 정확하다. 시세·시가총액은 전혀 없고, 절 하나가 수백 KB로 와서 클라이언트가 원하는 표를 놓치거나 절 이름을 틀려 실패하기 쉽다.
10. **eddyParkGG/bamsai** — 한국 주식과 하이퍼리퀴드 무기한선물의 가격 괴리를 보는 4종목 전용 차익거래 서버라 범위가 매우 좁다. 실적은 큐레이션된 뉴스 요약으로만 나오고 확정 재무나 시총 순위는 없으므로, 일반 증시 조회용으로 쓸 서버는 아니다.
11. **moss/alpha-mcp** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 유튜브·뉴스 발화를 엮은 AI 합성 이벤트 서버라 삼성전자 분기 실적 같은 헤드라인 수치는 맞게 잡혀 있지만, 확정치·전망·오기가 한 별칭 목록에 섞여 있어 재무 수치의 원천으로 쓰기엔 근거가 약하다. 시장 분위기·이슈 흐름을 훑는 용도에 맞고, 종목 재무나 시총 순위는 범위 밖이다.
12. **seoulmarkets/market-data** — DART 사업보고서 기반 상장사 연간 재무(연결/별도 구분 공시), 밸류에이션, KRX 지수 시계열을 주는 서버로, 올바른 인자(name·ticker)만 쓰면 삼성전자 연간 매출·영업이익이 정확히 나온다. 다만 분기 실적은 없고, 시총 정렬 기능이 없어 순위 질문에는 답하지 못하며, 틀린 인자를 조용히 무시해 클라이언트가 엉뚱한 목록을 받는 일이 잦다.
13. **jsymen1290/pokt-agent** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다(2026-11-03 채점). 그 뒤 도구 수가 바뀌었다(12→13, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 DART 공시 목록·정정 추적과 금리·환율·수출·아파트 실거래를 무료로 주는 금융 데이터 서버로, 공시 메타데이터는 정확했다. 다만 실적 수치는 kr_figure_check의 검증 결과(연간 주요계정)로만 우회해 얻을 수 있고 분기 실적·시가총액 순위 도구는 없어, 이 두…
14. **jaypark8780/baedang** — 한국·미국 배당 종목의 배당 이력·배당률·총수익률을 보는 배당 전용 서버다. 실적은 없다고 정직하게 답하지만, 규모 순위는 assetSize 결측 종목을 공시 없이 빼므로 시총 순위 대용으로 쓰면 SK하이닉스 같은 상위 종목을 놓친다. 배당 조회용으로만 쓸 만하다.
15. **trading/community** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 국내 종목 시세·업종 지도·거래대금 상위·해외 선행지표를 키 없이 주는 커뮤니티 서버지만 재무 실적과 시가총액 순위는 없다. 시장 분위기 확인용으로는 쓸 수 있으나 시총 순위 질문에는 잘못된 목록을 낳기 쉽다.
17. **dartpointai/dartpoint-mcp** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 도구 목록은 DART 기업정보·재무·주가·감성까지 넓게 갖췄지만 이번 회차에는 기업 코드 조회부터 모든 호출이 오류 표시 없는 빈 응답이라 실사용이 불가능했다. 빈 결과를 isError 없이 돌려주므로 모델이 '자료 없음'으로 오독할 위험도 있다.
18. **knockwatch/coin-check** — 업비트 원화 마켓 코인의 유의 종목·거래지원 종료·자체 신호 기록을 보는 가상자산 전용 서버라 주식 질문에는 답이 없다. 범위 밖 질문에 지어내지 않고 정직하게 거절하므로, 코인 거래소 경보 확인용으로만 고려할 만하다.

<sub>**빠진 등수** — 지난 채점 회차의 7위 Mrbaeksang/korea-stock-analyzer-mcp(이번 주 가동 확인 못 함([DOWN.md](DOWN.md))) · 8위 comepass/korean-companies(이번 주 가동 확인 못 함([DOWN.md](DOWN.md))) · 9위 kmgvv23/stock-data-mcp(이번 주 가동 확인 못 함([DOWN.md](DOWN.md))) · 16위 agentmaru/agentmaru(이번 주 가동 확인 못 함([DOWN.md](DOWN.md))). 순위는 매월 첫 화요일(14:00 KST)에만 다시 매기므로 그때까지 번호는 그대로 둔다 — 빈자리를 위로 당기면 재채점 없이 등수가 오른 것처럼 보인다.</sub>

<sub>순위는 **실제로 물어본 결과**다 — 같은 질문을 각 서버에 던지고 답변을 채점했다. 서버당 **3회** 물어 재현성까지 채점했다. 질문·호출기록·답변은 [answers/](answers)에, 채점은 [grades/](grades)에, 기준은 [JUDGING.md](JUDGING.md)에 있다.</sub>

<details><summary>채점됨 — 4위 이하 11건</summary>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [com.aikstockdata/mcp](https://github.com/na77tech-creator/aikstockdata) | 12 | 37 | 28 | 100% | 100% | 2 |
| [io.github.pipeworx-io/dart-kr](https://github.com/pipeworx-io/mcp-dart-kr) | 10 | 47 | 41 | 100% | 100% | 1 |
| [io.github.heubme2020/datasinking](https://github.com/heubme2020/datasinking) | 8 | 85 | 87 | 100% | 100% | 0 |
| [io.github.eddyParkGG/bamsai](https://github.com/eddyParkGG/bamsaikr) | 5 | 164 | **1013** | 100% | 0% | 0 |
| [land.moss/alpha-mcp](https://github.com/MosslandOpenDevs/alpha-mcp)<br><sub>Previously listed as `MosslandOpenDevs/alpha` → `land.moss/alpha-mcp` — same server; the rank was earned under the old name</sub> | 12 | 31 | 29 | 100% | 0% | 0 |
| [com.seoulmarkets/market-data](https://seoulmarkets.com/mcp) | 18 | 55 | 56 | 100% | 100% | 1 |
| [io.github.jsymen1290/pokt-agent](https://github.com/jsymen1290/pocket-agents) | 13 | 49 | 93 | 100% | 100% | 0 |
| [io.github.jaypark8780/baedang](https://baedang.info) | 3 | 24 | 39 | 100% | 100% | 0 |
| [kr.pe.trading/community](https://github.com/tradingpekr/trading) | 32 | 49 | 51 | 100% | 100% | 3 |
| [dartpointai/dartpoint-mcp](https://github.com/dartpointai/dartpoint-mcp) | 37 | 35 | 39 | 100% | 0% | 0 |
| [kr.co.knockwatch/coin-check](https://knockwatch.co.kr/ai) | 6 | 114 | 180 | 100% | 100% | 0 |

</details>

<details><summary>채점하지 않은 35건</summary>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [MarcoYou/open-proxy-mcp](https://github.com/MarcoYou/open-proxy-mcp) | 51 | 261 | 268 | 100% | 27% | — |
| [com.rheeshawpe/rheeshaw-data-tools](https://mcp.rheeshawpe.com) | 47 | 62 | 44 | 100% | 0% | — |
| [io.github.jsymen1290/pokt-agent-x402](https://x402.pokt-agent.com/) | 30 | 39 | 100 | 100% | 100% | — |
| [kr.gronox/finbridge](https://github.com/Jakechj/finbridge-mcp) | 29 | 94 | 102 | 100% | 100% | — |
| [emceeKim/korea-finance-mcp](https://github.com/emceeKim/korea-finance-mcp) | 25 | 195 | 195 | 100% | 100% | — |
| [app.value-up/valueup](https://value-up.app/mcp-guide) | 20 | 13 | 14 | 100% | 100% | — |
| [io.github.ballostark-wq/bifrost-kfinance-mcp](https://github.com/ballostark-wq/bifrost-kfinance-mcp) | 16 | 471 | 678 | 100% | 100% | — |
| [io.github.bubilife1202/crossfin](https://github.com/bubilife1202/crossfin) | 16 | 91 | 144 | 100% | 0% | — |
| [kr.goinsider/goinsider](https://github.com/go-insider/goinsider-mcp) | 15 | 36 | 55 | 100% | 100% | — |
| [app.apick/housing-finance](https://github.com/lead788/apick-mcp-servers) | 12 | 33 | 46 | 100% | 100% | — |
| [dev.workers.thenthenthen.korea-business-intelligence-mcp/korea-bi](https://webinstudio.co.kr) | 12 | 87 | 171 | 100% | 100% | — |
| [com.hedgenaru/data](https://hedgenaru.com/data) | 11 | 73 | **227** | 100% | 100% | — |
| [com.asia-pulse/asia-pulse](https://asia-pulse.com) | 10 | 103 | 103 | 100% | 100% | — |
| [io.github.oon4am-eng/hold](https://github.com/oon4am-eng/hold-mcp) | 10 | 243 | 418 | 100% | 100% | — |
| [io.github.zenithse1211/korea-dart-english-financials](https://github.com/zenithse1211/korea-dart-english-financials) | 8 | 46 | 59 | 100% | 100% | — |
| [app.apick/corporate-disclosure](https://github.com/lead788/apick-mcp-servers) | 7 | 35 | 33 | 100% | 100% | — |
| [com.cardtyranno/cardtyranno](https://cardtyranno.com/partners/api) | 7 | 209 | 219 | 100% | 100% | — |
| [kr.eocpa/myfss](https://eocpa.kr/myfss) | 6 | 176 | 174 | 100% | 100% | — |
| [com.airblockfz/stock-signal-kr](https://airblockfz.com) | 5 | 30 | 47 | 100% | 0% | — |
| [app.apick/market-rates](https://github.com/lead788/apick-mcp-servers) | 4 | 35 | 30 | 100% | 100% | — |
| [app.apick/bank-code](https://github.com/lead788/apick-mcp-servers) | 1 | 29 | 34 | 100% | 100% | — |
| [app.apick/biz-search-finance](https://github.com/lead788/apick-mcp-servers) | 1 | 35 | 46 | 100% | 100% | — |
| [app.apick/biz-search-venture](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 33 | 100% | 100% | — |
| [app.apick/crypto-market](https://github.com/lead788/apick-mcp-servers) | 1 | 40 | 61 | 100% | 100% | — |
| [app.apick/dart-company](https://github.com/lead788/apick-mcp-servers) | 1 | 46 | 40 | 100% | 100% | — |
| [app.apick/dart-disclosure](https://github.com/lead788/apick-mcp-servers) | 1 | 41 | 64 | 100% | 100% | — |
| [app.apick/exchange-rate](https://github.com/lead788/apick-mcp-servers) | 1 | 38 | 40 | 100% | 100% | — |
| [app.apick/get-consumer-usage-total](https://github.com/lead788/apick-mcp-servers) | 1 | 43 | 49 | 100% | 100% | — |
| [app.apick/get-mortgage-application](https://github.com/lead788/apick-mcp-servers) | 1 | 41 | 43 | 100% | 100% | — |
| [app.apick/get-mortgage-loan](https://github.com/lead788/apick-mcp-servers) | 1 | 38 | 85 | 100% | 100% | — |
| [app.apick/intl-interest-rate](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 29 | 100% | 100% | — |
| [app.apick/loan-interest-rate](https://github.com/lead788/apick-mcp-servers) | 1 | 31 | 29 | 100% | 100% | — |
| [app.apick/req-housing-loan-stage](https://github.com/lead788/apick-mcp-servers) | 1 | 77 | 39 | 100% | 100% | — |
| [app.apick/req-housing-pension-balance](https://github.com/lead788/apick-mcp-servers) | 1 | 44 | 42 | 100% | 100% | — |
| [app.apick/req-mortgage-loan](https://github.com/lead788/apick-mcp-servers) | 1 | 37 | 31 | 100% | 100% | — |

</details>

**분야 교정 3건** — 이 분야 검색어에 걸려 수집됐지만 **불러 보니 다른 것을 하는** 서버다. 남의 분야 질문으로 매긴 등수는 그 서버를 잰 값이 아니라서 순위에서 뺐다. 지우지는 않는다 — 찾는 사람이 있다.

| 서버 | 실제 분야 | 채점자가 확인한 것 |
|---|---|---|
| [chromato99/krx-rule-mcp](https://github.com/chromato99/krx-rule-mcp) | 법령·판례 | “시세·실적 같은 시장 데이터 없이 규범 텍스트만 돌려준다.” |
| [com.money2route/policy-fund](https://money2route.com) | 공공데이터·행정 | “시세·기업 실적이 아닌 정부 지원사업 공고 정보를 다룬다.” |
| [kr.vlsi/vlsi-korea](https://mcp.vlsi.kr/) | 미디어·뉴스 | “도구 대부분(기사 검색·최신 기사·일일 브리핑·뉴스 피드·용어집·Q&A·채용지수)이 반도체 산업 뉴스·지식 서비스이고 증시 도구는 반도체 관련 약 113종목의 지연 종가와 변동률 목록뿐이라 금융·증시 서버로 보기 어렵다.” |

## 부동산

> 두 질문(강남구 실거래 흐름·서울 아파트 유찰 다수 경매 물건)에 모두 실제로 쓸 만한 답을 낸 곳은 korea-realty와 auction-radar뿐이었고, 대부분의 서버는 실거래 아니면 경매 한쪽만 다뤄 다른 쪽은 정직하게 거절했다. 갈린 것은 실거래 쪽에서는 월별 추이와 구성효과까지 주느냐 스냅샷·개별 거래에 머무느냐였고, 경매 쪽에서는 유찰 횟수 필터와 총수 공시가 있느냐(auction-radar) 기일순 고정 목록뿐이냐(pagong·richgo)…

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [com.auction-radar/auction-radar](https://github.com/auction-radar/auction-radar-mcp) | 32 | 31 | 28 | 100% | 100% | 0 |
| [app.sallim/korea-realty](https://github.com/sallim-app/korea-realty) 🏠 <sub>무료 47/57</sub> | 57 | 88 | 108 | 100% | 100% | 4 |
| [ai.richgo.m/richgo](https://m.richgo.ai/developers/mcp.html) | 15 | 22 | 21 | 100% | 100% | 0 |

1. **auction-radar/auction-radar** — 서울 아파트 중 유찰 많은 경매 물건을 찾는 데는 이 묶음에서 가장 직접적이다 — 유찰 하한 필터, 조건 일치 총수 공시, 물건별 권리 위험 사유가 함께 나온다. 지역 실거래 시세는 주지 않고 지수 기반 지표만 주므로 시세 질문에는 보조로만 쓸 만하다.
2. **sallim/korea-realty** — 강남구 실거래 흐름은 월별 추이와 동일 단지 바스켓으로 구성효과를 갈라 주는 이 묶음에서 가장 쓸 만한 답을 냈다. 경매 유찰 목록은 물건 식별·특수물건 경고·하한 공시는 좋지만, alerts 도구가 저감 한 단계 낡은 최저가를 경고 없이 내보내고 기일 지난 행에 조회 상한을 소진해 목록이 짧으므로, 최저가는 사건 조회나 다른 출처로 반드시 다시 확인해야 한다.
3. **m/richgo** — 리치고 추정 시세와 동별 등락을 빠르게 보는 데는 쓸 만하지만 실거래 금액·추이는 구 단위로 주지 않는다. 경매 검색은 유찰 횟수 조건도 정렬도 없고 잘못된 인자를 조용히 무시해, '유찰 많은 물건'을 찾는 용도에는 맞지 않는다.
5. **pagong/auctions** — 경매 물건의 최저가·유찰 횟수·인수 가정 보증금 값 자체는 정확하지만, 검색이 기일순 10건 고정이고 용도 필터가 먹지 않아 '유찰 많은 서울 아파트'를 골라내는 데는 약하다. 실거래 시세는 다루지 않으므로 경매 단건 확인용으로 쓰는 것이 맞다.
6. **koreapropertydata/korea-real-estate** — 국토교통부 실거래 원장을 단지·면적·층·㎡당 가격까지 정확히 내주는 서버로, 개별 거래 확인 용도로는 믿을 만하다. 월별 중위가 같은 추세 집계는 무료 등급에서 막혀 있어 '요즘 시세 흐름'을 묻는 데는 반만 쓸 수 있고, 경매 자료는 없다.
9. **reevl/reevl-mcp** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 전국 아파트 단지를 대표가·거래량·전세가율·학군·AI 예측 같은 축으로 거르고 단위를 출력에 붙여 주므로, 조건에 맞는 단지를 고르는 용도로는 쓸 만하다. 대표가의 기준 시점이 출력에 없고 구 단위 추이를 주지 않아 '요즘 시세가 어떤가'에는 간접적으로만 답하며, 경매는 범위 밖이다.
10. **seoulstart/seoulstart** — 외국인 대상 구인·주거 정보 서비스로, 부동산 쪽은 국토교통부 신고 계약 기반의 지역별 월세·전세·매매 중위값을 준다. 강남구 매매 중위까지 받을 수 있지만 transaction 인자를 지정해야 하고 '서울 강남구' 표기를 못 읽어, 답변 모델이 놓치기 쉽다. 단지·개별 거래나 경매가 필요하면 다른 서버를 써야 한다.

<sub>**빠진 등수** — 지난 채점 회차의 4위 hoftlab/kr-realestate-mcp(이번 주 가동 확인 못 함([DOWN.md](DOWN.md))) · 7위 auction/court-auction(이번 주 가동 확인 못 함([DOWN.md](DOWN.md))) · 8위 goyo-studio/korean-real-estate-mcp(이번 주 가동 확인 못 함([DOWN.md](DOWN.md)); previously listed as `io.github.goyo-studio/korean-real-estate-mcp` → `goyo-studio/korean-real-estate-mcp` — same server; the rank was earned under the old name). 순위는 매월 첫 화요일(14:00 KST)에만 다시 매기므로 그때까지 번호는 그대로 둔다 — 빈자리를 위로 당기면 재채점 없이 등수가 오른 것처럼 보인다.</sub>

<sub>순위는 **실제로 물어본 결과**다 — 같은 질문을 각 서버에 던지고 답변을 채점했다. 서버당 **3회** 물어 재현성까지 채점했다. 질문·호출기록·답변은 [answers/](answers)에, 채점은 [grades/](grades)에, 기준은 [JUDGING.md](JUDGING.md)에 있다.</sub>

<details><summary>채점됨 — 4위 이하 4건</summary>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [net.pagong/auctions](https://www.pagong.net) | 7 | 283 | 286 | 100% | 100% | 0 |
| [com.koreapropertydata/korea-real-estate](https://github.com/naturalid/korea-real-estate-api) | 6 | 63 | 63 | 100% | 100% | 1 |
| [kr.co.reevl/reevl-mcp](https://reevl.co.kr/mcp)<br><sub>Previously listed as `exclusiveyon-a11y/reevl-plugins` → `kr.co.reevl/reevl-mcp` — same server; the rank was earned under the old name</sub> | 7 | 40 | 39 | 100% | 100% | 2 |
| [com.seoulstart/seoulstart](https://seoulstart.com/connect) | 7 | 389 | 405 | 100% | 100% | 2 |

</details>

<details><summary>채점하지 않은 46건</summary>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [app.apick/property-registry](https://github.com/lead788/apick-mcp-servers) | 24 | 44 | 68 | 100% | 100% | — |
| [app.apick/court-auction](https://github.com/lead788/apick-mcp-servers) | 23 | 73 | 59 | 100% | 100% | — |
| [app.apick/building-register](https://github.com/lead788/apick-mcp-servers) | 16 | 49 | 47 | 100% | 100% | — |
| [io.github.Houski/property-data](https://www.houski.ca/api-documentation/model-context-protocol) | 13 | 1267 | 1380 | 100% | 100% | — |
| [com.ipjimap/ipjimap](https://ipjimap.com) | 12 | 19 | 19 | 100% | 100% | — |
| [app.apick/real-estate-price](https://github.com/lead788/apick-mcp-servers) | 8 | 38 | 47 | 100% | 100% | — |
| [com.airblockfz/seoul-apt-signal](https://airblockfz.com)<br><sub>실거래가가 아니라 산식 미공개 매매신호. 분석 도구는 HTTP 402(사실상 유료)</sub> | 6 | 47 | 50 | 100% | 0% | — |
| [com.nakchalin/nakchalin-mcp](https://github.com/nakchalin/nakchalin-mcp) | 4 | 44 | 44 | 100% | 100% | — |
| [greenoceanplanet/r-one-mcp](https://github.com/greenoceanplanet/r-one-mcp) | 3 | 233 | 620 | 100% | 100% | — |
| [app.ulchu/ulchu](https://ulchu.app/guide/mcp) | 2 | 19 | 20 | 100% | 100% | — |
| [io.github.zenithse1211/korea-commercial-district](https://github.com/zenithse1211/korea-commercial-district-data) | 2 | 53 | 64 | 100% | 100% | — |
| [app.apick/apt-school](https://github.com/lead788/apick-mcp-servers) | 1 | 46 | 54 | 100% | 100% | — |
| [app.apick/auction-insight](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 31 | 100% | 100% | — |
| [app.apick/biz-search-realty](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 31 | 100% | 100% | — |
| [app.apick/bldrgst](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 33 | 100% | 100% | — |
| [app.apick/court-auction-ai](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 32 | 100% | 100% | — |
| [app.apick/court-auction-batch](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 32 | 100% | 100% | — |
| [app.apick/court-auction-changes](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 29 | 100% | 100% | — |
| [app.apick/court-auction-compare](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 31 | 100% | 100% | — |
| [app.apick/court-auction-docs](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 33 | 100% | 100% | — |
| [app.apick/court-auction-market-report](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 47 | 100% | 100% | — |
| [app.apick/court-auction-photos](https://github.com/lead788/apick-mcp-servers) | 1 | 35 | 58 | 100% | 100% | — |
| [app.apick/court-auction-recommend](https://github.com/lead788/apick-mcp-servers) | 1 | 35 | 53 | 100% | 100% | — |
| [app.apick/court-auction-search](https://github.com/lead788/apick-mcp-servers) | 1 | 54 | 62 | 100% | 100% | — |
| [app.apick/get-housing-bundle](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 33 | 100% | 100% | — |
| [app.apick/get-housing-loan-stage](https://github.com/lead788/apick-mcp-servers) | 1 | 31 | 49 | 100% | 100% | — |
| [app.apick/get-housing-pension-balance](https://github.com/lead788/apick-mcp-servers) | 1 | 39 | 36 | 100% | 100% | — |
| [app.apick/get-housing-refund-balance](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 35 | 100% | 100% | — |
| [app.apick/land-info](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 31 | 100% | 100% | — |
| [app.apick/land-report-jobs-status](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 30 | 100% | 100% | — |
| [app.apick/land-rt-price](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 29 | 100% | 100% | — |
| [app.apick/lease-safety-check](https://github.com/lead788/apick-mcp-servers) | 1 | 35 | 36 | 100% | 100% | — |
| [app.apick/pkg-jeonse-registry-check](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 75 | 100% | 100% | — |
| [app.apick/public-price](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 31 | 100% | 100% | — |
| [app.apick/registry-doc-verify](https://github.com/lead788/apick-mcp-servers) | 1 | 52 | 51 | 100% | 100% | — |
| [app.apick/registry-owner-match](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 35 | 100% | 100% | — |
| [app.apick/registry-realestate](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 34 | 100% | 100% | — |
| [app.apick/registry-realestate-search](https://github.com/lead788/apick-mcp-servers) | 1 | 29 | 74 | 100% | 100% | — |
| [app.apick/registry-restrictions](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 34 | 100% | 100% | — |
| [app.apick/registry-secured-rights](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 43 | 100% | 100% | — |
| [app.apick/req-housing-bundle](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 41 | 100% | 100% | — |
| [app.apick/req-housing-refund-balance](https://github.com/lead788/apick-mcp-servers) | 1 | 42 | 31 | 100% | 100% | — |
| [app.apick/rtms-rent](https://github.com/lead788/apick-mcp-servers) | 1 | 37 | 49 | 100% | 100% | — |
| [app.apick/rtms-trade](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 40 | 100% | 100% | — |
| [app.apick/std-price-commercial](https://github.com/lead788/apick-mcp-servers) | 1 | 39 | 33 | 100% | 100% | — |
| [app.apick/tool-court-auction](https://github.com/lead788/apick-mcp-servers) | 1 | 31 | 37 | 100% | 100% | — |

</details>

## 세금·재정

후보가 52건뿐이라 순위를 매기지 않았다. 52개 중 52개를 고르는 것은 순위가 아니라 목록이다.

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [kr.xdata/xboss-mcp](https://xboss.biz) | 562 | 812 | 1263 | 100% | 100% | — |
| [io.github.minsooparkk/korea-tax-law-mcp](https://github.com/minsooparkk/korea-tax-law-mcp) | 22 | 46 | 55 | 100% | 100% | — |
| [vescape-ai/korean-tax-plugin](https://github.com/hany202507/finance-ai-skills) | 22 | 33 | 85 | 100% | 100% | — |

## 지도·주소

후보가 12건뿐이라 순위를 매기지 않았다. 12개 중 12개를 고르는 것은 순위가 아니라 목록이다.

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [app.apick/korea-geo](https://github.com/lead788/apick-mcp-servers) | 40 | 55 | 54 | 100% | 100% | — |
| [com.gajamap/korea](https://gajamap.com/developers/) | 7 | 41 | 60 | 100% | 100% | — |
| [io.github.geon0814/piwoom](https://seoulsmokingmap.vercel.app/en/ai-connect) | 4 | 450 | 237 | 100% | 100% | — |

## 날씨·환경

후보가 1건뿐이라 순위를 매기지 않았다. 이 분야에서 응답한 서버가 하나라 비교할 상대가 없다.

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [com.elab-studio.daemun/daemun](https://daemun.elab-studio.com/) | 32 | 50 | 36 | 100% | 100% | — |

**분야 교정 1건** — 이 분야 검색어에 걸려 수집됐지만 **불러 보니 다른 것을 하는** 서버다. 남의 분야 질문으로 매긴 등수는 그 서버를 잰 값이 아니라서 순위에서 뺐다. 지우지는 않는다 — 찾는 사람이 있다.

| 서버 | 실제 분야 | 채점자가 확인한 것 |
|---|---|---|
| [io.github.sean-park-funda/korea-data-mcp](https://github.com/sean-park-funda/korea-data-mcp) | 기타 | “도구 6종이 한국관광공사 관광정보, 시내버스 정류소, 기상 평년값뿐이라 공공데이터 목록 검색이나 인구 통계는 다루지 않는다…” |

## 교통·이동

후보가 57건뿐이라 순위를 매기지 않았다. 57개 중 57개를 고르는 것은 순위가 아니라 목록이다.

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [app.apick/vehicle-history](https://github.com/lead788/apick-mcp-servers) | 19 | 85 | 53 | 100% | 100% | — |
| [app.apick/vehicle-data](https://github.com/lead788/apick-mcp-servers) | 13 | 102 | 69 | 100% | 100% | — |
| [com.pyungyo/mvno-plans](https://pyungyo.com/developers/) | 9 | 22 | 24 | 100% | 100% | — |

## 의료·복지

후보가 30건뿐이라 순위를 매기지 않았다. 30개 중 30개를 고르는 것은 순위가 아니라 목록이다.

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [app.apick/social-insurance](https://github.com/lead788/apick-mcp-servers) | 20 | 78 | 78 | 100% | 100% | — |
| [kr.kidspec/oracle](https://kidspec.kr) | 12 | 110 | **512** | 100% | 100% | — |
| [com.nitibrush/ai-window](https://www.nitibrush.com/data/) | 9 | 45 | 47 | 100% | 100% | — |

## 교육·문화

후보가 22건뿐이라 순위를 매기지 않았다. 22개 중 22개를 고르는 것은 순위가 아니라 목록이다.

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [io.github.buenosiempre-cmd/dongguk-rule-mcp](https://github.com/buenosiempre-cmd/dongguk-rule-mcp) | 16 | 56 | 65 | 88% | 100% | — |
| [io.github.teachwright/teachwright](https://github.com/teachwright/teachwright) | 16 | 50 | **473** | 100% | 100% | — |
| [com.k-agentpay/kaia-x402](https://github.com/k-agentpay/kaia-x402) | 9 | 117 | 117 | 100% | 0% | — |

**분야 교정 1건** — 이 분야 검색어에 걸려 수집됐지만 **불러 보니 다른 것을 하는** 서버다. 남의 분야 질문으로 매긴 등수는 그 서버를 잰 값이 아니라서 순위에서 뺐다. 지우지는 않는다 — 찾는 사람이 있다.

| 서버 | 실제 분야 | 채점자가 확인한 것 |
|---|---|---|
| [io.github.yousunjung84-edu/academyinfo](https://github.com/yousunjung84-edu/academyinfo-mcp)<br><sub>Previously listed as `yousunjung84-edu/academyinfo-mcp` → `io.github.yousunjung84-edu/academyinfo` — same server</sub> | 교육·문화 | “이름과 달리 학원이 아니라 대학알리미 기반 고등교육 통계 서버로, 공공데이터·행정 분야와는 주제가 다르며…” |

## 커머스·생활

> 이 분야에서 두 질문에 실제로 잘 답한 곳은 예약 재고를 실시간으로 쥔 숙박·골프 서버(marginauto·golftop)와 대전 동네 가게 예약 연결(hankok)이었고, 판매 순위는 어느 서버도 갖고 있지 않아 '인기'를 지어내지 않고 정직하게 거절하느냐가 질문 1을 갈랐다.

<sub>위 총평의 서버 수는 **분야 교정 전** 기준이다 — 이 분야에서 5건이 아래 「분야 교정」으로 빠졌다.</sub>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [kr.marginauto.calendar/stays](https://calendar.marginauto.kr/api/ai/) | 3 | 38 | 39 | 100% | 100% | 0 |
| [kr.golftop/booking](https://www.golftop.kr/mcp/server) | 3 | 26 | 37 | 100% | 100% | 0 |
| [com.ferrorium.daejeon/hankok](https://github.com/iamhuman-cheolheelee/daejeon-hankok-mcp) | 12 | 26 | 27 | 100% | 100% | 0 |

1. **calendar/stays** — 마진맥스가 파는 펜션·풀빌라의 날짜별 실시간 재고·총액·결제 링크까지 주는 서버로, '이 날 예약되나'에는 이 묶음에서 가장 직접적인 답을 낸다. 판매 순위는 없고 숙소 유형은 사실상 펜션 위주다.
2. **golftop/booking** — 골프장 빈 티타임을 날짜·지역·그린피로 찾아 예약 링크까지 주는 용도로는 정확하고 실시간이다. 판매 순위는 없고, 조인·양도는 전화 연결만 주므로 예약 자체는 골프탑 사이트에서 회원 로그인 후 해야 한다.
3. **daejeon/hankok** — 대전 동네 가게(맛집·미용실·네일)와 헤어 디자이너를 네이버 예약 주소와 함께 찾는 용도로는 정확하고 근거가 분명하다. 판매 순위 같은 상거래 지표는 없고, 개괄 질문에는 동네·업종을 정해 줘야 쓸 만한 답이 나온다.
5. **jitdot/catalog** — 타일·욕실도기 등 인테리어 자재 카탈로그의 규격·소비자가·재고 상태·설계 파일을 응답 시각과 함께 정직하게 주는 서버다. 판매 순위나 주문·예약은 다루지 않으므로 자재 사양·가격 조회 용도로 쓰기에 적합하다.
6. **sallim/korea-stay** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 전국 인허가 숙박업 원장과 관광공사 숙박 정보를 합친 숙소 검색 서버로, 판매량·인기·요금·재고가 없다는 사실을 출력에서 공시해 답변자가 세 번 다 인기 순위를 지어내지 않았다. 숙소 존재·업종 확인 용도로는 믿을 만하지만 예약·가격 비교는 원본 링크로 넘겨야 한다.
7. **wehome/stays** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(2→9, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 위홈의 국내 공유숙소를 지역·날짜·인원·가격대로 찾아 상세 링크를 주는 용도로 쓸 만하며, 날짜를 넣으면 가능 숙소만 거른다. 판매 순위는 없고 예약 실행은 사이트에서 해야 하며, 응답이 영어 표로 온다.
8. **therealkimc/ideukon** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(10→12, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 인터넷·TV·휴대폰 결합 요금을 기준일과 추천 제외 사유까지 공시하며 비교하는 용도로는 정직하고 쓸 만하다. 판매 순위나 예약·가입은 다루지 않으며, speed 같은 인자는 허용값 문자열로 넣어야 한다.
9. **oneulsanji/catalog** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(9→11, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 충남 천안 산지 먹거리 2종을 파는 작은 직판 스토어의 상품·정책을 정확히 주는 서버다. 판매 순위나 예약은 없고 상품 수가 매우 적어, 이 스토어의 상품·배송·교환 정책을 확인하는 용도로만 쓸 만하다.
10. **wooktech/led-sign-quote** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 대전·충청권 LED 전광판 업체의 견적·회사정보·FAQ 서버로, 범위 밖 질문을 정직하게 거절하고 견적 절차는 정확하다. 이 업체에 견적을 받으려는 용도로는 쓸 만하지만 일반 커머스 질문에는 범위가 좁고, FAQ 빈 결과에 붙는 엉뚱한 업종 안내 문구는 고쳐야 할 결함이다.
11. **timeplex/booking** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 서울 중심 비의료 뷰티(마사지·헤드스파·세신·메이크업 등) 18곳의 메뉴·가격·예약 링크를 주는 서버로, 판매량이 없다는 사실을 답변자가 정직하게 전할 수 있게 출력이 짜여 있다. 무엇을 예약할 수 있는지 알아보고 실제 예약 링크까지 가는 용도로는 쓸 만하고, 인기·판매 순위 용도로는 맞지 않는다.
12. **kattpish/alttelly** — 캐시백 적립 서비스 알뜰리의 제휴 스토어 적립률·조건을 묻는 용도로는 값이 정확하다. 다만 find_store 검색이 문장형 질의에 약해 실제 목록에 있는 스토어를 0건으로 돌려주는 경우가 있어, 넓은 질문에는 list_stores를 함께 보게 해야 한다.
13. **mcp/own-store-products** — 한 판매자(폴슨) 스마트스토어 상품의 가격·재고를 기록 시각과 함께 정직하게 주는 좁은 범위의 서버다. 인기·판매 순위나 예약은 다루지 않으므로 특정 상품명을 알고 가격을 확인하는 용도에만 맞다.
14. **celadon-wholesale-mcp/celadon-wholesale** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 미국·캐나다 사업자용 한국 스킨케어 도매 카탈로그로, 약관·가격·브랜드 규모 질문에는 정확하다. 판매량·인기 데이터는 없으므로 '잘 팔리는 것' 질문에는 쓰지 말고, 한국 소비자용 커머스가 아니라는 범위도 감안해야 한다.
15. **bidon/bidon** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다(2026-11-03 채점). 그 뒤 도구 수가 바뀌었다(4→5, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 한국 B2B 전자·산업 부품 품번·사양·판매처 검색 서버로, 견적 요청 절차와 매물·견적 건수를 정직하게 보여준다. 인기 상품 집계는 없으니 판매 동향 질문에는 쓰지 말고, 특정 품번 조달 용도로 쓰는 것이 맞다.
16. **marketpilot/marketpilot** — 〔이 문장은 2026-12-01 채점 기록이다 — 그 뒤 도구 수가 바뀌었다(27→29, 채점 당시 도구 이름 기록이 없어 무엇이 바뀌었는지는 모른다). 다음 채점 회차에서 다시 묻는다〕 소상공인 대상 마케팅 대행사(언론배포·플레이스 세팅·촬영·인쇄물)의 상품 카탈로그와 카드 결제 링크·상담 접수를 주는 서버로, 생활 쇼핑이 아니라 사업자용 서비스 구매 범위다. 판매 순위·예약은 없고 상품 목록이 통째로 와서 잘릴 수 있으니, 마케팅 상품 단가 확인과 주문 링크 발행 용도로 쓸 만하다.
17. **cacheby/search** — 연구용 시약·실험 소모품 B2B 마켓의 상품 검색·CAS 조회·가격 비교 서버로, 일반 생활 쇼핑이 아니라 연구실 구매 범위다. 판매 순위·예약·주문은 없고 무관한 낱말에도 결과를 돌려줄 때가 있어, 시약명이나 CAS 번호를 알고 가격·대체품을 찾는 용도로 쓸 만하다.
18. **www/dongdaemun** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 동대문 도매 신상품과 스톨 위치를 실시간으로 훑는 용도에는 적합하다. 다만 가격·판매량은 주지 않으므로 '잘 팔리는 것'을 묻는 데는 맞지 않고, 신상 목록을 판매 순위로 읽지 않도록 주의해야 한다.
19. **farmtempo/farmtempo** — 국내 도매시장 농산물 시세(등락·기준일·잠정 여부 공시)와 B2B 직거래 마켓을 함께 담은 서버로, 시세 쪽은 출처·기준일 공시가 정직하다. 판매량은 주지 않고 마켓 리스팅·RFQ는 현재 0건이라 거래 용도로는 아직 비어 있으며, 농산물 도매가 추이 확인 용도로 쓸 만하다.
20. **hotker/hotker** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 국내 통신 3사 휴대폰 구매 조건의 총비용·위약금·결합할인을 계산하는 서버로, 판매 순위나 예약 질문에는 답할 수 없다. 견적을 이미 가진 사용자가 비용을 계산하는 용도로는 의미가 있지만, 상품·판매조건 검색은 이번 회차에 0건이거나 백엔드 장애 상태였다.
21. **shift7667/cheapest-esim** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 한국 여행자용 eSIM 가격 비교로는 매일 수집 날짜와 출처를 밝히고 공식몰 교차확인까지 해 정확도가 높다. 다만 판매량 데이터는 없으므로 '많이 팔리는' 질문에 쓰면 답변 모델이 가격 순위나 누적 리뷰 수를 인기로 오독하기 쉽다는 점을 알고 써야 한다.
22. **atdev/supershopping** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 신품·중고를 한 번에 찾고 비교하는 용도에는 쓸 만하지만, 추천 도구의 reason 문구가 상품명 태그만으로 '판매량이 많다'고 단정하고 데이터가 2026-07 수집분이라 '요즘 잘 팔리는 것'을 묻는 데는 쓰면 안 된다.
23. **aminpiano/nara-tour** — 수원·경기 남부 단체여행사 한 곳의 회사 소개와 카카오톡 견적 상담 링크만 주는 서버다. 상품 목록·가격·예약 기능은 없으므로 여행 상품 탐색이나 예약 용도로는 쓸 수 없고, 이 여행사에 단체 견적을 문의하는 입구로만 쓸 만하다.
24. **nodajimarket/catalog** — 한국 공예·작가 작품을 해외 배송으로 파는 서버인데, 이번 측정에서 어떤 검색어·배송지로도 상품이 0건이고 전시도 0건이었다. 국내(KR) 배송은 지원하지 않으므로 국내 사용자에게는 쓸모가 없고, 카탈로그가 채워지기 전까지는 어떤 용도로도 권하기 어렵다.
25. **arcasos/arcasos-rentals** — 〔2026-12-01 회차에서 다시 묻지 않았다 — 점수·문장은 지난 채점 회차 기록 그대로다〕 서울·부산 단기 임대 매물을 자연어로 찾고 예약 요청 초안을 만드는 서버다. 매물 검색 용도로는 쓸 수 있지만, 검색 질의에 담긴 '인기'·'많이 팔리는' 같은 조건을 처리하지 못한다는 사실을 공시하지 않아 답변 모델이 관련도 순 결과를 인기 순위로 전하는 일이 세 번 다 일어났다.

<sub>**빠진 등수** — 지난 채점 회차의 4위 moaibuy/moa(이번 주 가동 확인 못 함([DOWN.md](DOWN.md))). 순위는 매월 첫 화요일(14:00 KST)에만 다시 매기므로 그때까지 번호는 그대로 둔다 — 빈자리를 위로 당기면 재채점 없이 등수가 오른 것처럼 보인다.</sub>

<sub>순위는 **실제로 물어본 결과**다 — 같은 질문을 각 서버에 던지고 답변을 채점했다. 서버당 **3회** 물어 재현성까지 채점했다. 질문·호출기록·답변은 [answers/](answers)에, 채점은 [grades/](grades)에, 기준은 [JUDGING.md](JUDGING.md)에 있다.</sub>

<details><summary>채점됨 — 4위 이하 21건</summary>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [com.jitdot/catalog](https://jitdot.com/developers/) | 5 | 285 | 266 | 100% | 100% | 0 |
| [app.sallim/korea-stay](https://stay.sallim.app) 🏠 | 4 | 64 | 68 | 100% | 100% | 0 |
| [me.wehome/stays](https://www.wehome.me) | 9 | 18 | 18 | 100% | 100% | 1 |
| [io.github.therealkimc/ideukon](https://gogoido.com/developers) | 12 | 51 | 40 | 100% | 100% | 0 |
| [com.oneulsanji/catalog](https://oneulsanji.com/developers/mcp) | 11 | 65 | 53 | 100% | 100% | 0 |
| [kr.co.wooktech/led-sign-quote](https://wooktech.co.kr) | 4 | 197 | 113 | 100% | 100% | 1 |
| [ai.timeplex/booking](https://timeplex.ai)<br><sub>뷰티·웰니스 예약. 등록 매장 18곳(2026-11-03 회차 확인)</sub> | 5 | 479 | 645 | 100% | 100% | 4 |
| [io.github.kattpish/alttelly](https://alttelly.com) | 4 | 268 | 273 | 100% | 100% | 1 |
| [com.folsn.mcp/own-store-products](https://mcp.folsn.com/public/) | 8 | 192 | 204 | 100% | 100% | 0 |
| [dev.workers.dermatologicalbeautyllc.celadon-wholesale-mcp/celadon-wholesale](https://celadonbeauty.com/pages/celadon-wholesale-connector-for-ai-assistants) | 5 | 31 | 28 | 100% | 100% | 2 |
| [kr.bidon/bidon](https://bidon.kr/ai-agent) | 5 | 118 | 129 | 100% | 100% | 1 |
| [it.marketpilot/marketpilot](https://www.marketpilot.it) | 29 | 43 | 38 | 100% | 100% | 0 |
| [com.cacheby/search](https://cacheby.com/developers) | 5 | 33 | 32 | 100% | 100% | 0 |
| [com.apmzoom.www/dongdaemun](https://github.com/apmleokeo-gif/apmzoom-mcp) | 5 | 31 | 44 | 100% | 100% | 2 |
| [com.farmtempo/farmtempo](https://farmtempo.com) | 43 | 49 | 60 | 100% | 100% | 2 |
| [ai.hotker/hotker](https://github.com/c2bcom10-ship-it/hotker) | 6 | 80 | 92 | 100% | 100% | 0 |
| [io.github.shift7667/cheapest-esim](https://github.com/shift7667/cheapest-esim-mcp) | 5 | 25 | 23 | 100% | 100% | 4 |
| [ai.atdev/supershopping](https://github.com/alex-hoyeol-choi/headless-commerce) | 8 | 56 | 61 | 100% | 100% | 3 |
| [io.github.aminpiano/nara-tour](https://github.com/aminpiano/naratour-mvp) | 3 | 33 | 55 | 100% | 0% | 0 |
| [com.nodajimarket/catalog](https://github.com/NodajiFi-Tokenomy/NodajiFi-Ecosystem) | 6 | 412 | 773 | 100% | 100% | 0 |
| [com.arcasos/arcasos-rentals](https://arcasos.com)<br><sub>주 단위 단기임차. 총계 미공시로 항상 10건에서 조용히 잘린다</sub> | 5 | 542 | 560 | 100% | 100% | 5 |

</details>

<details><summary>채점하지 않은 39건</summary>

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [com.moyoplan/moyo-public](https://www.moyoplan.com/mcp) | 17 | 50 | 47 | 100% | 100% | — |
| [kr.forkpin/forkpin](https://forkpin.kr/agent) | 17 | 83 | 105 | 100% | 100% | — |
| [com.tappuru/marketplace](https://tappuru.com) | 12 | 18 | 20 | 100% | 100% | — |
| [io.github.therealkimc/homelan](https://homelan.kr/developers) | 11 | 36 | 37 | 100% | 100% | — |
| [com.hyosic/price-window](https://hyosic.com/price/) | 9 | 43 | **145** | 100% | 100% | — |
| [net.hanip/prices](https://hanip.net/agents) | 9 | 140 | 227 | 100% | 100% | — |
| [com.jigumbuy/price](https://github.com/suhany558-cmd/jigumbuy1) | 8 | 30 | 30 | 100% | 100% | — |
| [dev.workers.hotdealmoa.hotdeal-moa-api/korea-deals](https://hotdeal-moa-api.hotdealmoa.workers.dev/llms.txt) | 8 | 52 | 53 | 100% | 100% | — |
| [com.badakga/coupang-price-history](https://badakga.com/ai/) | 7 | 39 | 31 | 100% | 100% | — |
| [io.github.pipeworx-io/kr-recalls](https://github.com/pipeworx-io/mcp-kr-recalls) | 7 | 47 | 73 | 100% | 100% | — |
| [dev.workers.loykim621.martgo/martgo](https://github.com/loykim621-lab/martgo-mcp) | 6 | 53 | 80 | 100% | 100% | — |
| [gift.giver/wreath](https://github.com/simpler2023/giver-mcp) | 6 | 37 | 22 | 100% | 100% | — |
| [studio001inc/coupang-korea-mcp](https://github.com/studio001inc/coupang-korea-mcp) | 6 | 75 | 53 | 100% | 100% | — |
| [com.altpackage/packages](https://altpackage.com/connect) | 5 | 31 | 49 | 100% | 100% | — |
| [com.bionlabservice/lab-supply](https://bionlabservice.com/) | 5 | 216 | 86 | 100% | 100% | — |
| [com.spaskorea/spas](https://spaskorea.com/) | 5 | 250 | 266 | 100% | 100% | — |
| [io.github.Ailxxx/naver-shopping-mcp-server](https://github.com/Ailxxx/naver-shopping-mcp-server) | 5 | 123 | 122 | 100% | 100% | — |
| [io.github.jjual28-cpu/cafe24-mall-gateway](https://mall-agent-gateway.vercel.app) | 4 | 296 | 250 | 100% | 100% | — |
| [com.chemnuri/ai-channel](https://chemnuri.com) | 3 | 67 | 60 | 100% | 100% | — |
| [com.getaicard/cards](https://getaicard.com) | 3 | 45 | 108 | 100% | 100% | — |
| [io.github.testJung/salgeol](https://github.com/testJung/salgeol) | 3 | 135 | 125 | 100% | 100% | — |
| [org.factindex/places](https://factindex.org) | 3 | 51 | 55 | 100% | 0% | — |
| [app.apick/parcel-tracking](https://github.com/lead788/apick-mcp-servers) | 2 | 42 | 30 | 100% | 100% | — |
| [com.inkflow1st/print-quote](https://inkflow1st.com/ai-connect) | 2 | 25 | 32 | 100% | 100% | — |
| [im.ttm.shop/catalog](https://shop.ttm.im/agents) | 2 | 226 | 83 | 100% | 100% | — |
| [app.apick/amazon-product](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 77 | 100% | 100% | — |
| [app.apick/app-reviews](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 31 | 100% | 100% | — |
| [app.apick/biz-search-beauty](https://github.com/lead788/apick-mcp-servers) | 1 | 34 | 30 | 100% | 100% | — |
| [app.apick/biz-search-cafe](https://github.com/lead788/apick-mcp-servers) | 1 | 33 | 33 | 100% | 100% | — |
| [app.apick/biz-search-food](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 31 | 100% | 100% | — |
| [app.apick/biz-search-seller](https://github.com/lead788/apick-mcp-servers) | 1 | 34 | 33 | 100% | 100% | — |
| [app.apick/coupang-product](https://github.com/lead788/apick-mcp-servers) | 1 | 36 | 35 | 100% | 100% | — |
| [app.apick/get-franchise-sales-total](https://github.com/lead788/apick-mcp-servers) | 1 | 35 | 42 | 100% | 100% | — |
| [app.apick/get-power-bill](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 32 | 100% | 100% | — |
| [app.apick/google-shopping-search](https://github.com/lead788/apick-mcp-servers) | 1 | 31 | 31 | 100% | 100% | — |
| [app.apick/price-watch](https://github.com/lead788/apick-mcp-servers) | 1 | 30 | 29 | 100% | 100% | — |
| [app.apick/req-consumer-usage-total](https://github.com/lead788/apick-mcp-servers) | 1 | 31 | 31 | 100% | 100% | — |
| [app.apick/req-franchise-sales-total](https://github.com/lead788/apick-mcp-servers) | 1 | 32 | 33 | 100% | 100% | — |
| [app.apick/req-power-bill](https://github.com/lead788/apick-mcp-servers) | 1 | 39 | 46 | 100% | 100% | — |

</details>

**분야 교정 5건** — 이 분야 검색어에 걸려 수집됐지만 **불러 보니 다른 것을 하는** 서버다. 남의 분야 질문으로 매긴 등수는 그 서버를 잰 값이 아니라서 순위에서 뺐다. 지우지는 않는다 — 찾는 사람이 있다.

| 서버 | 실제 분야 | 채점자가 확인한 것 |
|---|---|---|
| [com.kbeautyverified/ingredients](https://kbeautyverified.com/developers) | 공공데이터·행정 | “판매·구매·순위 기능 없이 식약처(MFDS)·EU CosIng·미국 FDA의 공식 규제 기록과 리콜 기록에 화장품 성분표를 대조하는 규제 조회 서버다.” |
| [com.kimchi-sushi/agent-mcp](https://kimchi-sushi.com) | 교육·문화 | “도구가 한일 유학·워킹홀리데이 안내와 커뮤니티 게시글 검색·조회뿐이고 상품 판매나 예약 도구가 없다.” |
| [com.oilpicker/oilpicker](https://oilpicker.com/ai) | 커머스·생활 | “도구 5종이 지역화폐 주유 할인율·실질 연료가 계산·가맹점 검색·지역 목록·링크 생성뿐이고 증권 데이터 도구가 없다.” |
| [com.selectbnbs/verify](https://selectbnbs.com/verify/agents/) | 공공데이터·행정 | “도구가 숙박 리스팅을 정부 숙박업 인허가 원장과 대조하는 검증·조회 두 개뿐이고 상품 판매나 예약 도구가 없다.” |
| [io.github.Youjg25/maison-de-talents](https://maisondetalents.com) | 기타 | “도구가 백화점·면세점·명품 매장 판매직 채용공고 검색·상세·연봉 벤치마크뿐이라 상품 판매나 예약을 다루지 않는다.” |

## 미디어·뉴스

후보가 26건뿐이라 순위를 매기지 않았다. 26개 중 26개를 고르는 것은 순위가 아니라 목록이다.

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [kr.or.kml/public](https://kml.or.kr/api/mcp.html) | 28 | 35 | 64 | 75% | 100% | — |
| [ai.smilestory/koreantoday](https://thekoreantoday.com) | 19 | 510 | 500 | 100% | 100% | — |
| [com.thekoreantoday/news](https://smilestory.thekoreantoday.com/) | 19 | 926 | 826 | 100% | 100% | — |

**분야 교정 1건** — 이 분야 검색어에 걸려 수집됐지만 **불러 보니 다른 것을 하는** 서버다. 남의 분야 질문으로 매긴 등수는 그 서버를 잰 값이 아니라서 순위에서 뺐다. 지우지는 않는다 — 찾는 사람이 있다.

| 서버 | 실제 분야 | 채점자가 확인한 것 |
|---|---|---|
| [com.hankookilbo.mcp/hankookilbo-mcp](https://github.com/hkilbo/hankookilbo-mcp) | 미디어·뉴스 | “상품·예약과는 무관한 미디어 서버다.” |

## 핀테크·인증

후보가 16건뿐이라 순위를 매기지 않았다. 16개 중 16개를 고르는 것은 순위가 아니라 목록이다.

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [app.apick/id-card-verify](https://github.com/lead788/apick-mcp-servers) | 10 | 55 | 45 | 100% | 100% | — |
| [app.apick/finance](https://github.com/lead788/apick-mcp) | 7 | 38 | 46 | 100% | 100% | — |
| [app.apick/bank-account](https://github.com/lead788/apick-mcp-servers) | 4 | 33 | 49 | 100% | 100% | — |

## 디렉토리·개발자도구

후보가 5건뿐이라 순위를 매기지 않았다. 5개 중 5개를 고르는 것은 순위가 아니라 목록이다.

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [io.github.yoorrard/codeitso](https://github.com/yoorrard/codeitso) | 7 | 67 | 146 | 100% | 100% | — |
| [io.github.Wonderfulian/kbv-server](https://github.com/Wonderfulian/kbv-server) | 6 | 166 | 166 | 100% | 100% | — |
| [com.mcpmoa/directory](https://mcpmoa.com/connect/) | 4 | 62 | **216** | 100% | 100% | — |

**분야 교정 1건** — 이 분야 검색어에 걸려 수집됐지만 **불러 보니 다른 것을 하는** 서버다. 남의 분야 질문으로 매긴 등수는 그 서버를 잰 값이 아니라서 순위에서 뺐다. 지우지는 않는다 — 찾는 사람이 있다.

| 서버 | 실제 분야 | 채점자가 확인한 것 |
|---|---|---|
| [com.saaskr/korean-saas-directory](https://saaskr.com/mcp) | 디렉토리·개발자도구 | “상품 판매나 예약을 하는 곳이 아니다.” |

## 기타

후보가 23건뿐이라 순위를 매기지 않았다. 23개 중 23개를 고르는 것은 순위가 아니라 목록이다.

| Server | Tools | Warm | Cold | Desc | Annot | Errors |
|---|---|---|---|---|---|---|
| [io.github.code0xff/1gateway](https://1gateway.dev) | 160 | 71 | 106 | 100% | 100% | — |
| [net.waitfor/community](https://waitfor.net) | 20 | 64 | 78 | 100% | 100% | — |
| [com.kwhmate/calculators](https://kwhmate.com/developers/) | 19 | 81 | 90 | 100% | 100% | — |

**분야 교정 1건** — 이 분야 검색어에 걸려 수집됐지만 **불러 보니 다른 것을 하는** 서버다. 남의 분야 질문으로 매긴 등수는 그 서버를 잰 값이 아니라서 순위에서 뺐다. 지우지는 않는다 — 찾는 사람이 있다.

| 서버 | 실제 분야 | 채점자가 확인한 것 |
|---|---|---|
| [io.github.richard-kim-79/jejusns](https://jejusns.com) | 커머스·생활 | “도구 17개 중 부동산은 제주 매물 검색·저장과 제주 아파트 시세 통계 3개뿐이고 나머지는 게시글·피드·채용·병의원·관광 통계라, 이 서버는 부동산 서버가 아니라 제주 지역 생활 커뮤니티 서버다.” |

## 표기

* **도구** — `tools/list`에 실제로 들어 있는 개수. 0이면 껍데기다
* **웜 / 콜드** — 연달아 부를 때 / 첫 호출(ms). 서버리스는 첫 호출에 기동 시간이 붙는다. 콜드가 웜의 3배를 넘으면 굵게 표시한다
* **설명 / 주석** — 도구에 설명이 붙은 비율 / `readOnlyHint` 같은 주석이 붙은 비율. **둘 다 없으면 모델이 그 도구를 언제 어떻게 쓸지 모른다** — 데이터가 정확해도 답에 도달하지 못한다
* 이름 옆 <sub>무료 N/M</sub> — 서버가 유료 게이트를 **스스로 공시**할 때만 붙는다. 없다고 무료라는 뜻이 아니다 — 밖에서는 판정할 수 없다
* 이름 밑 작은 글씨 — 불러 보고 알게 된 **그 서버의 성질**. 카탈로그형은 값이 아니라 데이터셋 위치를 주고, 집계 통계표는 개별 거래를 주지 않는다. 몰라서 헛짚는 자리라 표에 낸다
* **사실오류** — 그 서버로 답한 내용 중 채점자가 **실제와 다르다고 확인한** 건수. 서버가 틀린 값을 준 경우와 모델이 옮겨 적다 틀린 경우가 섞여 있고, 어느 쪽인지는 [grades/](grades)에 문장째 적혀 있다. `—`는 채점하지 않았다는 뜻이다
* 🏠 — 이 목록의 운영자가 만든 서버. **이 목록의 축을 고른 것도 같은 운영자다** — 축과 그 개정 이력은 [PROTOCOL.md](PROTOCOL.md)에 있다

## 측정 못 함

응답은 했지만 **비교할 값을 얻지 못한 35건.** 지우지 않고 여기 둔다 — “없다”가 아니라 **“우리가 못 봤다”**이기 때문이다. 대부분 도구 목록을 보는 데도 키를 요구한다. 키가 있으면 잘 도는 서버일 수 있다.

| 서버 | 증상 |
|---|---|
| [00data-kr/narajangteo-mcp](https://github.com/00data-kr/narajangteo-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [LimEulYoung/lawful-mcp](https://github.com/LimEulYoung/lawful-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [ai.0si/disclosures](https://0si.ai/developers.html#mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [ai.heyyumi/heyyumi](https://github.com/hmp-dev/heyyumi-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [ai.seldons/korea-business-trade](https://seldons.ai/mcp) | initialize는 됐는데 tools/list를 못 읽었다(HTTP 400) |
| [bigone-kcrew/alio-rag](https://github.com/bigone-kcrew/alio-rag) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [com.baroezip/mcp](https://baroezip.com/ai) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [com.beauticslab/mcp](https://github.com/websfactory/beauticslab-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [com.find-ref/find-ref](https://find-ref.com/connect/) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [com.founderssaid/founderssaid](https://founderssaid.com) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [com.goodsaegim/goodsaegim](https://www.goodsaegim.com) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [com.koreastockcheck/mcp](https://github.com/koreastockcheck/mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [com.mambabuilt/mcp-naver-blog-search](https://github.com/mambalabsdev/mcp-naver-blog-search) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [com.moyoplan/moyo](https://www.moyoplan.com/mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [com.wangbae/procurely](https://github.com/wangbae/procurely-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [epoko77-ai/korean-bill-debate-mcp](https://github.com/epoko77-ai/korean-bill-debate-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [io.github.STOA-company/quantus-cloud](https://github.com/STOA-company/quantus-plugins) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [io.github.ThatMojo/encarapi-mcp](https://github.com/ThatMojo/encarapi-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [io.github.didgmltmd/tech-radar](https://github.com/didgmltmd/tech-radar-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [io.github.hashscraper/mcp](https://github.com/hashscraper/mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [io.github.hyungseok2051/korea-data-mcp](https://github.com/hyungseok2051/korea-data-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [io.github.laplacetec/ecommerce-analytics](https://www.analytics-docs.laplacetec.com/guide/mcp/start) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [io.stockdrifts/mcp](https://github.com/Stockdrifts/stockdrifts-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [kr.3or4/3or4](https://3or4.kr) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [kr.co.airealty/lawmcp](https://github.com/artstock805/airealty-lawmcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [kr.co.internettrend/internettrend](https://internettrend.co.kr/mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [kr.co.jupgo/mcp](https://www.jupgo.co.kr/mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [kr.co.kweather.api/weather](https://api.kweather.co.kr/guides/weather-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [kr.co.prebid/prebid](https://prebid.co.kr/ai) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [kr.concat.rail/mcp](https://rail.concat.kr/guides/mcp/) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [kr.qnector/qnector](https://github.com/SJ-PARK-Yesnet/Qnector) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [kr.wandsol/patent-search](https://mcp.wandsol.kr) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [risingdream/taxlens-plugin](https://github.com/risingdream/taxlens-plugin) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [scvcoder/korean-privacy-law-mcp](https://github.com/scvcoder/korean-privacy-law-mcp) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |
| [simplelabs-hq/peritia-plugin](https://github.com/simplelabs-hq/peritia-plugin) | 인증 필요 — 키 없이는 도구 목록도 못 본다 |

## 우리 목록에 넣으려면

**우리에게 올릴 필요가 없다.** [공식 MCP 레지스트리](https://registry.modelcontextprotocol.io)에 등록하면 다음 회차에 자동으로 들어온다. 그쪽이 나은 이유는 우리만 읽는 게 아니라서다.

이미 등록했는데 여기 없다면 **우리 수집기의 버그일 수 있다** — 이슈로 알려 달라. 경쟁 서비스여도 받는다.

제출은 등재가 아니다. 실제로 `tools/list`에 응답해야 표에 오른다 — 우리가 통과시키고 말고 할 것이 없다.

## 고쳤다면 다시 잰다

이 표의 값은 **2026-12-20 그 순간의 기록**이다. 고쳤다면 [이슈](https://github.com/sallim-app/korea-mcp-index/issues)로 알려 달라 — 다음 회차에 다시 잰다. 경쟁 서비스여도 받는다.

**순위 채점(질문을 다시 던지는 것)은 회차 밖에서 우리가 먼저 하지 않는다.** 가동 측정(`tools/list` 실호출)은 매주 전수 다시 하지만, 답변 채점은 매월 정규 회차에만 한다 — 회차 사이에 바뀐 게 없는 서버에 질문을 또 던지는 것은 새 정보가 아니라 남의 서버에 지우는 부하다. 그래서 그 사이엔 신호를 받는다.

이런 것도 같은 창구다 — **우리 쪽 잘못일 수 있다.**

* 분야가 틀렸다 (검색어가 분야를 정하므로 실제로 하는 일과 어긋날 수 있다)
* 주소를 잘못 짚었다 (README에서 추정한 주소라 서버가 아니라 우리가 틀린 것)
* 채점이 틀렸다 — 답변·근거·채점이 [answers/](answers)·[grades/](grades)에 그대로 있으니 어느 문장이 왜 틀렸는지 짚어 달라

**순위는 전원 동시에만 다시 잰다 — 운영자인 우리도 예외가 아니다.** 우리는 고칠 때마다 다시 잴 수 있고 남은 그럴 수 없다. 개별 재측정을 순위에 반영하면 우리 서버만 계단식으로 올라가고 남은 자기 최악의 순간에 박제된다. 실제로 우리는 이 표의 지적을 받아 우리 서버를 고치고 다시 쟀지만 **그 결과를 순위에 넣지 않았다** — 기록은 [answers/](answers)에 ‘정규 회차 아님’으로 남겨 두었다.

## 어떻게 재나

```
collect  공식 레지스트리 전수 + GitHub 검색 + mcpmoa 공개 API + 제보(tips.json)
         + 게시 이력 이어받기 — 한 번 실은 서버가 안 잡히면 되살려 다시 판정한다
filter   한국 관련성(한글·.go.kr·기관명) → 후보 좁히기
enrich   README에서 엔드포인트·패키지·기관 도메인 추출
classify 분야·데이터제공형 판정 (LLM, 결과는 classification.json에 고정)
measure  tools/list 실호출 — 가동·도구수·지연·설명·주석          [매주]
answer   분야별 실제 질문을 서버에 던져 답하게 한다 (Haiku)       [매월]
grade    그 답을 원문과 대조해 채점한다 (Opus) → 순위             [매월]
render   이 문서
```

**가동은 매주, 순위는 매월 첫 화요일**(14:00 KST)에 다시 잰다. 서버가 안 바뀌면 채점 결과도 안 바뀌는데 매주 재호출하는 것은 새 정보가 아니라 남의 서버에 지우는 부하다.

두드릴 때는 `tools/list` 3회(콜드 1 + 웜 2), 사이에 간격을 두고, User-Agent로 우리를 밝힌다. 같은 호스트는 한 번에 하나씩만 두드리고 같은 서버 호출 사이 간격도 그대로 두며, 서로 다른 호스트만 동시에(최대 8곳) 잰다.

**가동 지표는 돌리면 같은 값이 나온다** — 원자료가 [measured.json](measured.json)·[candidates.json](candidates.json)에 있다. **순위는 그렇지 않다** — 채점이 모델 판단이라 같은 입력에도 흔들린다. 얼마나 흔들리는지를 우리가 직접 재서 [variance/](variance)에 공개해 두었다. 우리가 1위인 자리일수록 이 두 문장을 함께 읽어 달라.

**다른 가중치로 다시 계산해 보라고 표를 펴 두었다** — [axes.csv](axes.csv)는 게시된 모든 축을 서버 1행 × 축 1열로 편 것이고, `python3 recompute.py --verify`는 **이 문서의 머릿수가 원자료에서 그대로 나오는지** 검사한다. 원자료를 올려 두는 것과 그 원자료로 게시본이 재현되는 것은 다른 주장이라 후자를 기계로 건다.

## 믿으면 안 되는 부분

* **정확성은 분야마다 질문 두 개로만 봤다.** 그 두 문항이 그 분야를 대표한다는 보장은 없다. 질문은 공개돼 있으니(`questions.py`) 더 나은 질문을 알려 달라
* **채점자도 모델이다.** 근거를 전부 공개하는 것으로 줄일 수는 있어도 없앨 수는 없다. 답변은 약한 모델(Haiku)이 만들고 채점은 강한 모델(Opus)이 하는데, 그 이유와 실측 근거는 [JUDGING.md](JUDGING.md)에 있다
* **세 번 물었어도 '갈릴 수 있다'까지만 말한다.** 서버마다 세 회차가 무엇이 갈렸고 서버 탓인지 모델 탓인지는 [grades/](grades)의 `재현성`에 적었지만, 몇 %로 갈리는지는 이 표본(질문 두 개 × 3회)으로 못 댄다
* **한 분야를 여러 채점자가 나눠 채점했다.** 순위는 원 기록으로 정했지만, 표의 점수 칸은 묶음이 다르면 그대로 견줄 수 없다 — 어느 서버가 어느 묶음이었는지와 엄격함이 갈린 자리는 [grades/](grades)의 `순위_근거`에 있다
* **한 순위표에 두 채점 회차의 기록이 섞여 있다.** 이번 회차에 다시 묻지 않은 서버는 지난 회차 기록으로 순위에 있고 줄 머리에 〔다시 묻지 않았다〕로 적었다 — 서로 다른 날의 답을 견준 것이라, 그 사이 서버가 고쳤거나 나빠졌으면 등수에 반영되지 않았다
* **측정 항목을 우리가 골랐다.** 원자료 공개로 줄일 수는 있어도 없앨 수는 없다 — 무엇을 고정했고 무엇을 언제 왜 바꿨는지는 [PROTOCOL.md](PROTOCOL.md)에 있다. **결과를 본 뒤에 바꾼 적이 한 번 있고**, 그 건도 거기 적어 두었다
* **측정 지점은 한국 한 곳이다.** 지역 차단·지연은 못 가르고, 국외에서 재면 값이 다를 수 있고 아직 확인하지 않았다
* **콜드는 한 번뿐이다.** 그 순간 그 서버가 자고 있었을 수 있다
* **못 잰 것이 더 많다.** 후보 중 123건은 주소도 패키지도 찾지 못했다. “작동하지 않는다”가 아니라 **확인하지 못했다**는 뜻이다 — 그 밖에 133건은 배포 패키지는 확인했으나 원격 주소가 없어 응답을 못 쟀다
* **후보를 전부 두드리지도 않았다.** 한국 관련성까지 통과한 후보 1733건 중 **591건은 한 번도 두드리지 않았다** — 이름·제목·설명 문자열만 보는 키워드 판정기가 `review`로 미뤘고 측정은 그 판정기의 `keep`만 읽었기 때문이다. 그중 **167건은 우리 LLM 분류기가 데이터 제공형이라고 판정한 것**이다(KOSIS·DART·특허청·법령). [그 명단](https://mcp-index.sallim.app/not-measured) — 그중 167건은 다음 회차부터 측정 모집단에 **새로** 넣는다. **2026-09-14 이전 게시본은 이 차이를 적지 않고 잰 것의 합계를 「후보 전체」라고 적었다**

---

## 라이선스

코드·문서·우리가 만든 측정값은 [MIT](LICENSE). **응답 발췌는 각 서버 운영자의 것**이고 우리는 측정 근거로 인용했을 뿐이다 — 400~500자로 제한하고 개인정보 패턴을 가린다. 내려 달라고 하면 내린다.

---

생성 `render_readme.py` · 웹판 <https://mcp-index.sallim.app> · 마지막 측정 2026-12-20 · 운영 [sallim-app](https://github.com/sallim-app)
