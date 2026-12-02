"""워런 버핏 96년 일대기 슬라이드 (사용자 PDF 디자인 기반). python3 build.py → out/slides.pdf, out/slide_NN.png, out/narration.txt"""
import os, html, json
import subprocess
os.makedirs('out', exist_ok=True)
IMG = 'file://' + os.path.abspath('img') + '/'

# (레이아웃, 이미지, 이미지 위치, 내용 html, 나레이션)
S = []
def slide(layout, body, narr, img=None, side='right', badge=None, foot=None, layout_override=None):
    S.append(dict(layout=layout_override or layout, body=body, narr=narr, img=img, side=side, badge=badge, foot=foot))

def rows(items):
    return '<div class="rows">' + ''.join(f'<div class="row"><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in items) + '</div>'

slide('split', '''
<div class="chip">별세</div>
<h1 class="cover">워런 버핏<br><em>96년의 기록</em></h1>
<div class="rule"></div>
<div class="years">1930 – 2026</div>
<div class="sub">2026년 12월 1일 · 향년 96세</div>
<div class="sub2">“평화롭게 잠들었다”</div>''',
"안녕하세요, 이라도시입니다. '오마하의 현인' 워런 버핏이 세상을 떠났습니다. 버크셔 해서웨이는 우리 시각으로 12월 2일 아침, 버핏이 향년 아흔여섯으로 평화롭게 별세했다고 밝혔습니다. 사인과 장소는 공개하지 않았습니다. 그레그 에이블 CEO는 '역사는 워런을 역사상 가장 위대한 투자자로 기록할 것'이라고 추모했습니다. 오늘은 별세 소식과 함께, 그가 걸어온 96년을 정리해 보겠습니다.",
img='cover.jpg')

TL = [('1930', '오마하 출생'), ('1942', '11세 첫 주식'), ('1965', '버크셔 인수'), ('2006', '재산 기부 시작'), ('2025', '은퇴 발표'), ('2026', '별세')]
tl = ''.join(f'<div class="node {"up" if i % 2 == 0 else "down"}" style="left:{8 + i * 16.8}%"><div class="dot"></div><div class="lab"><b>{y}</b><span>{t}</span></div></div>' for i, (y, t) in enumerate(TL))
slide('full', f'''
<div class="eyebrow"><b>01</b> — 생애</div>
<h2>96년의 생애</h2><div class="rule"></div>
<div class="timeline"><div class="line"></div>{tl}</div>''',
"그의 96년을 먼저 한눈에 보겠습니다. 오마하에서 태어나 열한 살에 첫 주식을 샀고, 1965년 버크셔를 인수했습니다. 2006년부터 재산을 본격적으로 기부하기 시작했고, 지난해 은퇴를 발표한 뒤 올해 세상을 떠났습니다. 하나씩 짚어 보겠습니다.")

slide('split', '''
<div class="eyebrow"><b>02</b> — 1930 ~ 1950년대</div>
<h2>오마하의 소년</h2><div class="rule"></div>''' + rows([('1930', '오마하 출생'), ('11세', '첫 주식 3주'), ('스승', '벤저민 그레이엄')]),
"버핏은 1930년 네브래스카주 오마하에서 태어났습니다. 열한 살에 처음으로 주식 세 주를 샀을 만큼 일찍 투자에 눈을 떴고요. 컬럼비아 경영대학원에서 '가치투자의 아버지' 벤저민 그레이엄을 스승으로 만났습니다. 그리고 평생 고향 오마하를 떠나지 않았습니다.",
img='q00_1.jpg', badge='오마하 · Unsplash')

slide('split', '''
<div class="eyebrow"><b>03</b> — 1965</div>
<h2>망해 가던 섬유회사</h2><div class="rule"></div>
<div class="kw">100년 넘은 섬유회사</div>
<div class="arrow">↓</div>
<div class="hero">투자 지주회사로</div>
<div class="quote">“한 모금 남은 담배꽁초”</div>''',
"인생을 바꾼 회사는 1965년에 찾아옵니다. 당시 버크셔 해서웨이는 백 년 넘은 뉴잉글랜드의 섬유회사였고, 사업은 기울고 있었습니다. 버핏 스스로도 한 모금 남은 담배꽁초 같은 회사였다고 말했죠. 그는 이 회사의 껍데기를 투자 지주회사로 바꿨고, 이것이 60년 복리의 출발점이 됐습니다.",
img='mill.jpg', badge='AI 생성 일러스트')

# 복리 차트 (로그 스케일, 연 19.9% vs 10.4%)
import math
def pts(r):
    out = []
    for y in range(1965, 2025):
        v = (1 + r) ** (y - 1965); x = 60 + (y - 1965) / 59 * 1000; yy = 520 - math.log10(v) / 5 * 500
        out.append(f'{x:.0f},{yy:.0f}')
    return ' '.join(out)
grid = ''.join(f'<line x1="60" x2="1060" y1="{520 - k * 100}" y2="{520 - k * 100}" class="g"/><text x="44" y="{530 - k * 100}" class="ax">{["1", "10", "100", "1천", "1만", "10만"][k]}배</text>' for k in range(6))
chart = f'''<svg viewBox="-90 0 1490 600" class="chart">{grid}
<polyline points="{pts(0.104)}" class="sp"/><polyline points="{pts(0.199)}" class="bk"/>
<text x="1080" y="{520 - math.log10(55023) / 5 * 500 + 14}" class="lb gold">버크셔 5만 5천 배</text>
<text x="1080" y="{520 - math.log10(391) / 5 * 500 + 14}" class="lb blue">S&amp;P 500 391배</text>
<text x="60" y="580" class="ax">1965</text><text x="1000" y="580" class="ax">2024</text></svg>'''
slide('full', f'''
<div class="eyebrow"><b>04</b> — 60년 복리</div>
<h2>1달러가 5만 5천 달러로</h2><div class="rule"></div>
<div class="chartwrap">{chart}<div class="side"><div class="big gold">연 19.9%</div><div class="cap">버크셔</div><div class="big blue">연 10.4%</div><div class="cap">S&amp;P 500</div></div></div>''',
"그 결과는 숫자가 말해 줍니다. 1965년에 버크셔에 넣은 1달러는 2024년에 5만 5천 달러가 됐습니다. 같은 기간 미국 대표 지수인 S&P 500에 넣었다면 391달러였습니다. 1년에 20% 가까운 수익을 60년 동안 이어 간 결과입니다.",
foot='1965~2024 · 버크셔 해서웨이 연차보고서')

slide('split', '''
<div class="eyebrow"><b>05</b> — 지금의 버크셔</div>
<h2>현금을 만드는 회사</h2><div class="rule"></div>
<div class="kw">보험 · 철도 · 에너지</div>
<div class="hero">약 3,800억 달러</div><div class="cap">보유 현금 (2026년 9월 말)</div>
<div class="kw2">분기 영업이익 127억 달러</div>''',
"오늘의 버크셔는 주식만 가진 회사가 아닙니다. 보험과 철도, 에너지 회사들이 꾸준히 현금을 벌어들입니다. 지난 3분기에만 영업이익이 127억 달러였고, 쌓아 둔 현금은 약 3,800억 달러에 이릅니다.",
img='energy.jpg', badge='AI 생성 일러스트')

BARS = [('애플', 25), ('아메리칸 익스프레스', 15), ('알파벳', 12), ('코카콜라', 11), ('뱅크오브아메리카', 8)]
bars = ''.join(f'<div class="bar"><span class="bn">{n}</span><span class="bt"><i style="width:{p * 3.6}%"></i></span><span class="bp">{p}%</span></div>' for n, p in BARS)
slide('full', f'''
<div class="eyebrow"><b>06</b> — 포트폴리오</div>
<h2>뼈대는 그대로</h2><div class="rule"></div>
<div class="bars">{bars}</div>
<div class="sum"><div class="big gold">72%</div><div class="cap">상위 5개 비중</div></div>''',
"주식 포트폴리오의 뼈대도 그대로입니다. 애플이 약 4분의 1을 차지하고, 아메리칸 익스프레스, 알파벳, 코카콜라, 뱅크오브아메리카가 뒤를 잇습니다. 이 다섯 종목이 전체의 70%를 넘습니다.",
foot='2026년 9월 30일 13F 기준 · 매수·매도 권유 아님')

slide('split', '''
<div class="eyebrow"><b>07</b> — 승계</div>
<h2>승계는 끝나 있었다</h2><div class="rule"></div>''' + rows([('2025.5', '은퇴 발표'), ('2026.1', '에이블 CEO'), ('2026.9', '하워드 의장')]),
"다행히 승계는 이미 끝나 있었습니다. 버핏은 지난해 5월 은퇴를 발표했고, 올해 1월 그레그 에이블이 CEO를 맡았습니다. 9월에는 아들 하워드 버핏이 이사회 의장이 됐고, 버핏은 명예회장으로 물러났습니다. 버핏 없는 버크셔를 이미 준비해 둔 셈입니다.",
img='handshake.jpg', badge='AI 생성 일러스트')

slide('split', '''
<div class="eyebrow"><b>08</b> — 에이블 체제</div>
<h2>현금을 움직이다</h2><div class="rule"></div>''' + rows([('2분기', '순매수 전환'), ('알파벳', '100억 달러 투자'), ('자사주', '3분기 96억 달러')]),
"에이블 체제의 첫해는 달랐습니다. 버핏이 현금을 쌓기만 하던 마지막 몇 년과 달리, 2분기에는 14분기 만에 다시 주식을 더 사는 쪽으로 돌아섰습니다. 알파벳에 100억 달러를 넣었고, 3분기에는 자사주도 96억 달러어치 사들였습니다.",
img='q01_0.jpg', badge='Unsplash', foot='매수·매도 권유 아님')

slide('split', '''
<div class="eyebrow"><b>09</b> — 기부와 유산</div>
<h2>재산은 세상으로</h2><div class="rule"></div>''' + rows([('2006', '기부 시작'), ('2026.11', '55억 달러 기부'), ('2034', '네 재단으로')]),
"버핏은 번 돈을 세상에 돌려주기로 한 사람이기도 합니다. 2006년부터 재산을 본격적으로 기부하기 시작했고, 별세 2주 전에도 55억 달러어치 주식을 가족 재단에 내놓았습니다. 남은 지분은 2034년까지 자녀들이 운영하는 네 재단으로 넘어갈 예정입니다.",
img='gates.jpg', badge='2015 주주총회, 빌 게이츠와 · Wikimedia')

slide('split', '''
<div class="eyebrow gold">LAST MESSAGE</div>
<div class="en">“Kindness<br>compounds.”</div>
<div class="ko">친절은 복리로 늘어납니다</div>
<div class="cap">2026년 추수감사절 메시지</div>
<div class="rule"></div>
<div class="rip">삼가 고인의 명복을 빕니다</div>''',
"그 기부와 함께 남긴 추수감사절 메시지가 사실상 마지막 인사가 됐습니다. 친절은 복리로 늘어난다, 그것도 찰리와 내가 산 그 무엇보다 더 좋은 수익률로. 평생 복리를 말해 온 투자자다운 마지막 문장이었습니다. 삼가 고인의 명복을 빕니다. 궁금한 점은 댓글로 남겨 주세요. 감사합니다.",
layout_override='center')

CSS = '''
:root{--navy:#0b1426;--navy2:#111d35;--gold:#e5bd72;--blue:#8fb1e6;--ink:#f4f1ea;--mute:#9aa8c0}
*{margin:0;padding:0;box-sizing:border-box}
body{background:var(--navy);font-family:'Noto Sans KR',sans-serif;color:var(--ink)}
.page{width:1920px;height:1080px;position:relative;overflow:hidden;page-break-after:always;
 background:radial-gradient(120% 90% at 20% 10%,#14233f 0%,var(--navy) 60%,#070d1a 100%)}
.img{position:absolute;top:0;bottom:0;width:44%;background-size:cover;background-position:center}
.img.right{right:0}.img.pos-gates{background-position:22% 40%}.img.left{left:0}
.img.right{border-left:5px solid var(--gold)}
.badge{position:absolute;top:34px;right:34px;background:rgba(5,10,20,.75);color:#cdd5e3;font-size:22px;padding:8px 16px;border-radius:8px;z-index:3}
.txt{position:absolute;top:0;bottom:0;left:100px;width:calc(56% - 160px);display:flex;flex-direction:column;justify-content:center}
.full .txt{width:calc(100% - 220px);justify-content:flex-start;padding-top:96px}
.eyebrow{font-size:34px;color:var(--mute);letter-spacing:.02em;margin-bottom:22px}.eyebrow b{color:var(--gold);font-weight:700;margin-right:6px}
.eyebrow.gold{color:var(--gold);letter-spacing:.12em}
.chip{display:inline-block;align-self:flex-start;background:var(--gold);color:#1a1405;font-weight:900;font-size:46px;padding:10px 30px;letter-spacing:.1em;margin-bottom:36px}
h1.cover{font-family:'Noto Serif KR',serif;font-weight:600;font-size:148px;line-height:1.14;letter-spacing:-.02em}
h1.cover em{font-style:normal;color:var(--gold)}
h2{font-family:'Noto Serif KR',serif;font-weight:600;font-size:104px;line-height:1.15;letter-spacing:-.02em}
.rule{width:120px;height:4px;background:var(--gold);margin:40px 0 46px}
.years{font-family:'Noto Serif KR',serif;font-size:96px;color:var(--ink)}
.sub{font-size:52px;color:var(--ink);margin-top:22px;font-weight:700}.sub2{font-family:'Noto Serif KR',serif;font-size:56px;color:var(--gold);margin-top:16px}
.hero{font-size:104px;font-weight:900;color:var(--gold);line-height:1.1;letter-spacing:-.02em;margin:6px 0 26px}
.kw{font-size:64px;font-weight:700;line-height:1.35;margin-bottom:14px}
.kw2{font-size:58px;font-weight:700;margin-top:26px}
.arrow{font-size:72px;color:var(--gold);line-height:1;margin:4px 0 10px}
.quote{font-family:'Noto Serif KR',serif;font-size:56px;color:var(--mute);margin-top:12px}
.cap{font-size:40px;color:var(--mute)}
.rows{display:flex;flex-direction:column;gap:38px}
.row{display:flex;align-items:baseline;gap:40px}
.row .k{font-size:76px;font-weight:900;color:var(--gold);min-width:300px;letter-spacing:-.02em}
.row .v{font-size:70px;font-weight:700}
.timeline{position:relative;height:620px;margin-top:170px}
.timeline .line{position:absolute;left:0;right:0;top:300px;height:6px;background:var(--gold)}
.node{position:absolute;top:300px;width:0}
.node .dot{position:absolute;left:-22px;top:-19px;width:44px;height:44px;border-radius:50%;background:var(--navy);border:6px solid var(--gold)}
.node .lab{position:absolute;left:-190px;width:380px;text-align:center}
.node.up .lab{bottom:50px}.node.down .lab{top:56px}
.lab b{display:block;font-size:84px;font-weight:900;color:var(--gold);line-height:1.05}
.lab span{display:block;font-size:52px;font-weight:700;margin-top:6px}
.node.down .lab b{order:2}
.chartwrap{display:flex;align-items:center;gap:30px;margin-top:-10px}
.chart{width:1180px;height:505px}
.chart .g{stroke:#2a3858;stroke-width:2}.chart .ax{fill:var(--mute);font-size:26px;text-anchor:end}
.chart text.ax[x="60"],.chart text.ax[x="1000"]{text-anchor:start}
.chart .bk{fill:none;stroke:var(--gold);stroke-width:9}.chart .sp{fill:none;stroke:var(--blue);stroke-width:7}
.chart .lb{font-size:44px;font-weight:900}.gold{color:var(--gold);fill:var(--gold)}.blue{color:var(--blue);fill:var(--blue)}
.side{white-space:nowrap}.side .big{font-size:84px;font-weight:900;line-height:1.1}.side .cap{margin-bottom:34px}
.bars{display:flex;flex-direction:column;gap:30px;width:1100px;margin-top:20px}
.bar{display:flex;align-items:center;gap:26px}
.bn{width:480px;text-align:right;font-size:56px;font-weight:700}
.bt{flex:1;height:70px}.bt i{display:block;height:100%;background:linear-gradient(90deg,#b8914d,var(--gold));border-radius:0 8px 8px 0}
.bp{width:150px;font-size:60px;font-weight:900;color:var(--gold)}
.sum{position:absolute;right:130px;top:500px;text-align:center}.sum .big{font-size:190px;font-weight:900;line-height:1}
.en{font-family:'Noto Serif KR',serif;font-size:150px;line-height:1.08;letter-spacing:-.01em}
.ko{font-size:72px;font-weight:700;color:var(--gold);margin:34px 0 14px}
.rip{font-family:'Noto Serif KR',serif;font-size:100px;font-weight:600}
.center .txt{left:0;width:100%;align-items:center;text-align:center}
.center .rule{margin:50px auto}
.center{background:radial-gradient(70% 70% at 50% 45%,#16264a 0%,var(--navy) 65%,#050a14 100%)}
.foot{position:absolute;left:110px;bottom:42px;font-size:28px;color:var(--mute)}
.pno{position:absolute;right:46px;bottom:38px;font-size:28px;color:var(--mute)}
.narr{padding:90px 110px}.narr h3{font-family:'Noto Serif KR',serif;font-size:64px;font-weight:600;margin-bottom:40px}
.narr p{font-size:31px;line-height:1.62;margin-bottom:24px;color:#e6e2d8}.narr p b{color:var(--gold);margin-right:14px;font-size:26px}
'''

def page(i, s):
    img = f'<div class="img {s["side"]} pos-{s["img"].split('.')[0]}" style="background-image:url({IMG}{s["img"]})"></div>' if s['img'] else ''
    badge = ''
    foot = f'<div class="foot">{s["foot"]}</div>' if s['foot'] else ''
    return f'<section class="page {s["layout"]}">{img}{badge}<div class="txt">{s["body"]}</div>{foot}<div class="pno">{i + 1:02d} / {len(S):02d}</div></section>'

def narr_pages():
    out, cur, n = [], [], 0
    for i, s in enumerate(S):
        L = len(s['narr'])
        if n + L > 1050 and cur: out.append(cur); cur, n = [], 0
        cur.append(f'<p><b>▶ 화면 {i + 1}</b>{html.escape(s["narr"])}</p>'); n += L + 60
    out.append(cur)
    return ''.join(f'<section class="page narr"><h3>나레이션 원고{" (이어서)" if k else ""}</h3>{"".join(c)}</section>' for k, c in enumerate(out))

doc = f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;900&family=Noto+Serif+KR:wght@600&display=block" rel="stylesheet">
<style>@page{{size:1920px 1080px;margin:0}}{CSS}</style></head><body>
{"".join(page(i, s) for i, s in enumerate(S))}{narr_pages()}</body></html>'''
open('out/slides.html', 'w').write(doc)
open('out/narration.txt', 'w').write('\n\n'.join(f'▶ 화면 {i + 1}\n{s["narr"]}' for i, s in enumerate(S)) + '\n')
json.dump([s['narr'] for s in S], open('out/narration.json', 'w'), ensure_ascii=False, indent=1)

subprocess.run(['node', 'render.js', str(len(S))], check=True)
print(len(S), 'slides')
