# 확인하지 못한 서버

2026-12-20 측정에서 **우리가 살아있음을 확인하지 못한** 목록. **사망 명단이 아니다** — 확인 못 함(unverified)과 죽음 확인(down)은 다른 값이고, 이 문서는 그 둘을 갈라 싣는다.

`죽음 확인`은 호스트가 없다는 직접 증거(DNS에 이름 없음·연결 거부)가 있을 때만 붙인다. 그 밖의 전부 — 4xx·5xx·타임아웃·TLS 오류 — 는 `확인 못 함`이다. 우리 두드리개가 못 본 것을 남의 사망으로 적지 않기 위해서다.

고쳤거나 우리가 주소를 잘못 짚었다면 이슈로 알려 달라. 다음 회차에 다시 잰다.

## 죽음 확인 — 호스트가 없거나 운영 종료가 공지됐다 — 17건

이 줄만 **우리가 사망을 주장하는 것**이다. 근거는 DNS 미해결·연결 거부처럼 우리 클라이언트 규격과 무관한 신호, 또는 운영자가 응답으로 알린 그 주소의 운영 종료뿐이다(그때는 그 주소만 끝났고 증상 칸에 이전 주소를 적는다).

| 서버 | 판정 | 증상 | 주소 |
|---|---|---|---|
| [ai.smithery/alphago2580-naramarketmcp](https://github.com/alphago2580/naramarketmcp) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://server.smithery.ai/@alphago2580/naramarketmcp/mcp` |
| [ai.smithery/hjsh200219-pharminfo-mcp](https://github.com/hjsh200219/pharminfo-mcp) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://server.smithery.ai/@hjsh200219/pharminfo-mcp/mcp` |
| [ai.smithery/isnow890-data4library-mcp](https://github.com/isnow890/data4library-mcp) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://server.smithery.ai/@isnow890/data4library-mcp/mcp` |
| [ai.smithery/jjlabsio-korea-stock-mcp](https://github.com/jjlabsio/korea-stock-mcp) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://server.smithery.ai/@jjlabsio/korea-stock-mcp/mcp` |
| [app.wishpool/korea-invoice-mcp](https://github.com/junter1989k-ai/korea-invoice-mcp) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://inv-kr.wishpool.app/mcp` |
| [com.agentmaru/agentmaru](https://agentmaru.com) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://agentmaru.com/mcp` |
| [com.kimnchai/marine-conditions](https://mulddae.kimnchai.com) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://marine-conditions-playmcp.fly.dev/mcp` |
| [com.theprotoclinical/commerce](https://www.theprotoclinical.com/) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://www.theprotoclinical.com/api/ucp/mcp` |
| [goyo-studio/korean-real-estate-mcp](https://github.com/goyo-studio/korean-real-estate-mcp) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://realestate-api.goyostudio.io/mcp` |
| [hlucent/airkorea-realtime-mcp](https://github.com/hlucent/airkorea-realtime-mcp) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://airkorea-realtime-mcp.fly.dev/mcp` |
| [hlucent/realestate-stats-mcp](https://github.com/hlucent/realestate-stats-mcp) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://realestate-stats-mcp.fly.dev/mcp` |
| [hlucent/safemap-uv-index-mcp](https://github.com/hlucent/safemap-uv-index-mcp) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://safemap-uv-index-mcp.fly.dev/mcp` |
| [io.github.lichtsalz/korea-data](https://github.com/lichtsalz/korea-data) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://notonlystock.com/korea/mcp` |
| [io.github.namuaix/seoul-tourism](https://mcp.namu.ai.kr) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://mcp.namu.ai.kr/mcp` |
| [io.github.prsky99/rag-city-korean-law](https://github.com/prsky99/rag-city-korean-law) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://document-garden-heath-month.trycloudflare.com/mcp` |
| [kr.videocreate/free-shorts](https://videocreate.kr/) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://videocreate.kr/mcp` |
| [xyz.comepass/korean-companies](https://agents.comepass.xyz) | 죽음 확인 | URLError: <urlopen error [Errno -2] Name or service not known> | `https://agents.comepass.xyz/mcp` |

## 확인 못 함 — 등록된 주소 — 38건

관리자가 공식 레지스트리에 **직접 등록한** 주소다. 주장이 강하지만 **그래도 사망 판정이 아니다** — 우리가 확인하지 못했다는 뜻이다.

| 서버 | 판정 | 증상 | 주소 |
|---|---|---|---|
| [app.apick/biz-search-pro](https://github.com/lead788/apick-mcp-servers) | 확인 못 함 | HTTP 404 | `https://apick.app/mcp/biz-search-pro` |
| [app.getnunchi.jangbogi/jangbogi](https://jangbogi.getnunchi.app/) | 확인 못 함 | HTTP 404 | `https://jangbogi.getnunchi.app/mcp` |
| [app.ncha/encha](https://github.com/vincenzo0219/encha) | 확인 못 함 | HTTP 404 | `https://ncha.app/mcp` |
| [com.boltena/erp](https://boltena.com/ai) | 확인 못 함 | HTTP 401 — 인증 요구처럼 보이지만 MCP 응답이 아니다… | `https://app.boltena.com/api/ext/mcp` |
| [com.empresskorea/kbeauty-agent-commons](https://empresskorea.com/kb-agent-network/) | 확인 못 함 | HTTP 403 — 인증 요구처럼 보이지만 MCP 응답이 아니다… | `https://empresskorea.com/kb-agent-network/mcp` |
| [com.intoperson.auction/court-auction](https://auction.intoperson.com/) | 확인 못 함 | HTTP 502 | `https://auction.intoperson.com/mcp` |
| [com.intoperson.bid/bid-conditions](https://bid.intoperson.com/) | 확인 못 함 | HTTP 502 | `https://bid.intoperson.com/mcp` |
| [com.moaibuy/moa](https://moaibuy.com) | 확인 못 함 | TimeoutError: The read operation timed out | `https://moaibuy.com/mcp` |
| [com.mumulbo/korean-law](https://mumulbo.com/developers) | 확인 못 함 | URLError: <urlopen error timed out> | `https://mumulbo.com/mcp` |
| [com.nmjib/nmjib](https://github.com/Deall-International/nmjib-mcp) | 확인 못 함 | HTTP 403 — 인증 요구처럼 보이지만 MCP 응답이 아니다… | `https://nmjib.com/api/mcp` |
| [com.whooing/whooing](https://whooing.com) | 확인 못 함 | HTTP 404 | `https://whooing.com/mcp` |
| [io.github.CLNS-KR/clns](https://github.com/CLNS-KR/CLNS-KR) | 확인 못 함 | HTTP 503 | `https://clns-kr.onrender.com/mcp` |
| [io.github.CLNS-KR/frnc](https://github.com/CLNS-KR/FRNC) | 확인 못 함 | HTTP 503 | `https://frnc.onrender.com/mcp` |
| [io.github.CLNS-KR/grnt](https://github.com/CLNS-KR/GRNT) | 확인 못 함 | HTTP 503 | `https://grnt-kr.onrender.com/mcp` |
| [io.github.CSOAI-ORG/korea-ai-basic-act-mcp](https://github.com/CSOAI-ORG/korea-ai-basic-act-mcp) | 확인 못 함 | HTTP 404 | `https://api.meok.ai/v1/governance/korea-ai-basic-act` |
| [io.github.HyosikPark/kr-apt-trades](https://hawker-gateway.fly.dev) | 확인 못 함 | URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in… | `https://hawker-gateway.fly.dev/mcp/kr-apt-trades` |
| [io.github.HyosikPark/kr-district-codes](https://hawker-gateway.fly.dev) | 확인 못 함 | URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in… | `https://hawker-gateway.fly.dev/mcp/kr-district-codes` |
| [io.github.HyosikPark/kr-holidays](https://hawker-gateway.fly.dev) | 확인 못 함 | URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in… | `https://hawker-gateway.fly.dev/mcp/kr-holidays` |
| [io.github.Mobiss11/daepak-mcp](https://github.com/Mobiss11/daepak-mcp) | 확인 못 함 | URLError: <urlopen error timed out> | `https://daepak.com/mcp` |
| [io.github.SongT-50/korean-agriculture-mcp](https://github.com/SongT-50/korean-agriculture-mcp) | 확인 못 함 | HTTP 503 | `https://korean-agriculture-mcp.onrender.com/mcp` |
| [io.github.SongT-50/korean-news-mcp](https://github.com/SongT-50/korean-news-mcp) | 확인 못 함 | HTTP 503 | `https://korean-news-mcp.onrender.com/mcp` |
| [io.github.SongT-50/korean-public-data-mcp](https://github.com/SongT-50/korean-public-data-mcp) | 확인 못 함 | HTTP 503 | `https://korean-public-data-mcp.onrender.com/mcp` |
| [io.github.SongT-50/korean-stock-mcp](https://github.com/SongT-50/korean-stock-mcp) | 확인 못 함 | HTTP 503 | `https://korean-stock-mcp.onrender.com/mcp` |
| [io.github.a-mashiro-art/jp-data](https://jp-data-api-production.up.railway.app) | 확인 못 함 | HTTP 404 | `https://jp-data-api-production.up.railway.app/mcp` |
| [io.github.a01038137493-coder/easybuilder-directory](https://builder.easyagency.co.kr/llms.txt) | 확인 못 함 | HTTP 200 | `https://builder.easyagency.co.kr/mcp` |
| [io.github.bakyang2/kr-crypto-intelligence](https://github.com/bakyang2/kr-crypto-intelligence) | 확인 못 함 | TimeoutError: The read operation timed out | `https://mcp.printmoneylab.com/mcp` |
| [io.github.experimory-crypto/korea-commerce](https://github.com/experimory-crypto/naver-map-scraper-examples) | 확인 못 함 | HTTP 401 — 인증 요구처럼 보이지만 MCP 응답이 아니다… | `https://magenta-courser--korea-commerce-mcp.apify.actor/mcp` |
| [io.github.experimory-crypto/korea-local-data](https://github.com/experimory-crypto/naver-map-scraper-examples) | 확인 못 함 | HTTP 401 — 인증 요구처럼 보이지만 MCP 응답이 아니다… | `https://magenta-courser--korea-local-data-mcp.apify.actor/mcp` |
| [io.github.hoftlab/kr-realestate-mcp](https://kr-realestate-mcp.gamto.workers.dev/) | 확인 못 함 | HTTP 404 | `https://kr-realestate-mcp.gamto.workers.dev/mcp` |
| [io.github.leejaejeon/beobi-daneun-got](https://jake-asus.tail2c6a90.ts.net) | 확인 못 함 | HTTP 404 | `https://jake-asus.tail2c6a90.ts.net/law/mcp` |
| [io.github.loved0543-dotcom/kdata-gate](https://github.com/loved0543-dotcom/kdata-gate-mcp) | 확인 못 함 | HTTP 404 | `https://kdata-gate.vercel.app/mcp` |
| [io.github.namen-ceo/factbat-public-record-locator](https://factbat.com/finder?src=mcp-pulsemcp) | 확인 못 함 | HTTP 410 | `https://factbat.com/mcp` |
| [io.github.sean-park-funda/korea-ocean-mcp](https://github.com/sean-park-funda/korea-ocean-mcp) | 확인 못 함 | HTTP 404 | `https://korea-ocean-mcp.picks-site.workers.dev/mcp` |
| [io.github.soskimdw/kr-quant-intel-mcp](https://github.com/soskimdw/kr-quant-intel-mcp) | 확인 못 함 | HTTP 401 — 인증 요구처럼 보이지만 MCP 응답이 아니다… | `https://hardy-ogress-apk--kr-quant-intel-mcp.apify.actor/mcp` |
| [io.github.theluckystrike/pubdev-dart-flutter-ecosystem-mcp](https://github.com/theluckystrike/pubdev-dart-flutter-ecosystem-mcp) | 확인 못 함 | HTTP 404 | `https://pubdev-dart-flutter-ecosystem-mcp.lipmichal.workers.dev/mcp` |
| [io.github.theluckystrike/upbit-korea-crypto-markets-mcp](https://github.com/theluckystrike/upbit-korea-crypto-markets-mcp) | 확인 못 함 | HTTP 404 | `https://upbit-korea-crypto-markets-mcp.lipmichal.workers.dev/mcp` |
| [io.github.whdrnr2583-cmd/koreanpulse](https://github.com/whdrnr2583-cmd/koreanpulse) | 확인 못 함 | HTTP 502 | `https://mcp.koreanpulse.dev/mcp` |
| [one.aisa/seo-serp-other-engines](https://aisa.one) | 확인 못 함 | HTTP 404 | `https://mcp.aisa.one/seo-serp-other-engines/mcp` |

## 확인 못 함 — 추정 주소 — 17건

우리가 README에서 뽑은 **추정** 주소다. **우리가 주소를 잘못 짚었을 수 있다** — 그 서버가 죽었다는 뜻으로 읽지 마라.

| 서버 | 판정 | 증상 | 주소 |
|---|---|---|---|
| [042Jason/kosis-mcp](https://github.com/042Jason/kosis-mcp) | 확인 못 함 | HTTP 404 | `https://kosis-mcp-production.up.railway.app/mcp` |
| [HYR-Brobo/molit_DB_mcp](https://github.com/HYR-Brobo/molit_DB_mcp) | 확인 못 함 | UnicodeEncodeError: 'latin-1' codec can't encode character '\ub0b4' in position… | `https://내-서비스.onrender.com/mcp` |
| [Mrbaeksang/korea-stock-analyzer-mcp](https://github.com/Mrbaeksang/korea-stock-analyzer-mcp) | 확인 못 함 | HTTP 404 | `https://korea-stock-analyzer-mcp-production.up.railway.app/mcp` |
| [chexteam1-svg/opendart-mcp](https://github.com/chexteam1-svg/opendart-mcp) | 확인 못 함 | HTTP 404 | `https://opendart-mcp-37uz.onrender.com/mcp` |
| [chrisryugj/archhub-mcp](https://github.com/chrisryugj/archhub-mcp) | 확인 못 함 | URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in… | `https://archhub-mcp.fly.dev/mcp` |
| [hwain-ai/Real-Estate-Location-Analyzer_MCP](https://github.com/hwain-ai/Real-Estate-Location-Analyzer_MCP) | 확인 못 함 | HTTP 404 | `https://immortal0900-real-estate-location-analyzer-mcp.hf.space/gradio_api/mcp/sse` |
| [iiacjay/incheon-airport-mcp](https://github.com/iiacjay/incheon-airport-mcp) | 확인 못 함 | HTTP 404 | `https://incheon-airport-mcp-production.up.railway.app/mcp` |
| [janghoyeol/korea-data-mcp](https://github.com/janghoyeol/korea-data-mcp) | 확인 못 함 | HTTP 429 | `https://korea-data-mcp.onrender.com/mcp` |
| [jeonghwanko/coffee-price-mcp](https://github.com/jeonghwanko/coffee-price-mcp) | 확인 못 함 | HTTP 410 | `https://coffee.pryzm.gg/coffee/mcp` |
| [kmgvv23/stock-data-mcp](https://github.com/kmgvv23/stock-data-mcp) | 확인 못 함 | HTTP 404 | `https://stock-data-mcp-production.up.railway.app/mcp` |
| [lucidwatper/Kosis-mcp](https://github.com/lucidwatper/Kosis-mcp) | 확인 못 함 | HTTP 400 | `https://kosis-mcp-70b9.onrender.com/mcp` |
| [obundh/korea-public-data-catalog-mcp](https://github.com/obundh/korea-public-data-catalog-mcp) | 확인 못 함 | HTTP 404 | `https://korea-public-data-catalog-mcp-production.up.railway.app/mcp` |
| [seolcoding/korean-stat-mcp](https://github.com/seolcoding/korean-stat-mcp) | 확인 못 함 | HTTP 401 — 인증 요구처럼 보이지만 MCP 응답이 아니다… | `https://korean-stat-mcp.seolcoding.com/mcp` |
| [sjh9714/electronics-price-mcp](https://github.com/sjh9714/electronics-price-mcp) | 확인 못 함 | HTTP 404 | `https://electronics-price-mcp.jinhyuk9714.workers.dev/mcp` |
| [vescape-ai/korean-dart-plugin](https://github.com/vescape-ai/korean-dart-plugin) | 확인 못 함 | HTTP 404 | `https://agent-plugins.org/schemas/1.0.0/mcp` |
| [wnsrb003/kr-recall-mcp](https://github.com/wnsrb003/kr-recall-mcp) | 확인 못 함 | HTTP 406 | `https://mcpize.com/mcp` |
| [yonghwan1106/korea-culture-mcp](https://github.com/yonghwan1106/korea-culture-mcp) | 확인 못 함 | HTTP 404 | `https://korea-culture-mcp.vercel.app/mcp` |

---

[← 목록으로](README.md)
