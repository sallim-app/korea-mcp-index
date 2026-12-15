import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0,ROOT)
from privacy import publishable  # 공개 전 개인정보 가림+발췌 500자 상한(LICENSE 약속, 2026-12-11·12-15)
D=os.environ.get('MCPIDX_ROUND_DIR','/tmp/mcpidx-1201'); A=os.environ.get('MCPIDX_ANSWERS_DIR',ROOT+'/answers')
skip=set(open(D+'/skip.txt').read().split())
why={'apick-business':'도구가 API 키를 요구해 키 없이는 답하지 않았다 — 1회차에서 멈췄다',
     'apick-finance':'두 질문에 맞는 도구가 목록에 없어 답변자가 도구를 부르지 않았다 — 1회차에서 멈췄다',
     'finbridge':'모든 도구가 HTTP 401(인증 필요)이라 1회차에서 멈췄다',
     'open-proxy-mcp':'도구가 사용자 본인의 OpenDART API 키를 요구해 키 없이는 답하지 않았다 — 1회차에서 멈췄다',
     'den-archi':'도구가 HTTP 401(no_key)로 답해 키 없이는 답하지 않았다 — 1회차에서 멈췄다',
     'pipeworx-kr-law':'법령 도구가 사용자 본인의 법제처 OC 키를 요구했다(auth_required) — 1회차에서 멈췄다',
     'korean-law-mcp':'서버가 2026-11-17 운영 종료를 공지하고 법령 조회를 하지 않았다 — 1회차에서 멈췄다',
     'r-one-mcp':'도구가 인증키 없음(NO-KEY)을 공시하고 데이터를 주지 않았다 — 1회차에서 멈췄다',
     'bifrost-kfinance':'데이터 도구가 x402 결제를 요구했고 무료 안내 도구만 응답했다 — 1회차에서 멈췄다',
     'houski-property-data':'데이터 도구가 api_key를 요구했고 필드 설명 도구만 응답했다 — 1회차에서 멈췄다',
     'songt50-korean-stock-mcp':'호출한 도구가 데이터 대신 "API 오류:"만 돌려줬고 한 호출은 120초 넘게 응답하지 않았다 — 1회차에서 멈췄다'}
n=0
for l in open(D+'/names.tsv'):
    c,name,slug,url,cur=l.rstrip('\n').split('\t')
    rs=[r for r in (1,2,3) if os.path.exists(f'{D}/runs/{slug}/r{r}.md')]
    if not rs: print('NO RUNS',slug); continue
    k=len(rs)
    alias=f' 지금 표기 이름은 `{cur}`(같은 주소의 같은 서버).' if cur!=name else ''
    if slug in skip:
        head=(f"# {name}\n\n> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 호출 주소 `{url}`.{alias}\n"
              f"> **2·3회차를 묻지 않았다** — {why[slug]}. 판정은 grades/의 해당 서버 항목에 있다.\n")
    else:
        head=(f"# {name}\n\n> 2026-12-01 정규 월간 채점 회차 · 답변자 Haiku · 같은 질문을 서로 못 보는 독립 세션으로 "
              f"**{k}회** 물었다({'·'.join(map(str,rs))}회차). 호출 주소 `{url}`.{alias}\n")
    body="\n\n---\n\n".join(open(f'{D}/runs/{slug}/r{r}.md').read().strip() for r in rs)
    open(f'{A}/{slug}.md','w').write(publishable(head+"\n\n---\n\n"+body+"\n")); n+=1
print('wrote',n)
