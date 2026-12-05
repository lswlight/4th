"""장면 HTML 생성. 각 장면: (id, 오디오 번호 또는 None, 길이(None이면 오디오), html, 단계 큐 목록)
큐: 0 = 시작, 'a|b' = 받아쓰기 단어(앞 큐 이후 처음 나오는 것), 0.4 = 오디오 길이 비율"""
import json, os
M = json.load(open('maps.json'))
OUT = 's'; os.makedirs(OUT, exist_ok=True)
SC = []
META = '2.5mg · 4주 기준 · 2026.12'
FX = '$1=1,322.7원 · ¥100=830.73원 · €1=1,425.57원 · £1=1,709.94원'

def page(body, bg=None, shade='shade', grid=True):
    b = f'<div class="bgimg" style="background-image:url(../img/{bg}.jpg)"></div><div class="{shade}"></div>' if bg else ''
    g = '<div class="grid"></div>' if grid and not bg else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../base.css"><script src="../anim.js"></script></head>
<body><div id="stage">{b}{g}{body}</div></body></html>'''

def part(n, t): return f'<div class="part"><b>PART {n}</b><span>{t}</span></div>'
def meta(t=META): return f'<div class="meta">{t}</div>'
def tag(k): return {'공식': '<span class="tag t-off">공식</span>', '보도': '<span class="tag t-rep">보도</span>', '추정': '<span class="tag t-est">추정</span>', '분석': '<span class="tag t-est">분석</span>'}[k]
def A(s, x, y, html, a='fade', o=None, w=None, extra='', cls=''):
    st = f'left:{x}px;top:{y}px;' + (f'width:{w}px;' if w else '') + extra
    oo = f' data-o="{o}"' if o is not None else ''
    return f'<div class="abs {cls}" data-s="{s}"{oo} data-a="{a}" style="{st}">{html}</div>'
def cnt(v, pre='', suf='', dec=0, cls='num'):
    return f'<span class="{cls}" data-count="{v}" data-pre="{pre}" data-suf="{suf}" data-dec="{dec}">{pre}{v}{suf}</span>'
def add(id, audio, html, cues, dur=None):
    open(f'{OUT}/{id}.html', 'w').write(html); SC.append(dict(id=id, audio=audio, cues=cues, dur=dur))

FL = {'kr': '🇰🇷', 'jp': '🇯🇵', 'us': '🇺🇸', 'fr': '🇫🇷', 'de': '🇩🇪', 'uk': '🇬🇧'}

# ---------------- PART 0 ----------------
def tile(s, x, y, fl, name, price, label, col, glow=None):
    g = f' data-glow="{glow}"' if glow is not None else ''
    return A(s, x, y, f'''<div class="card"{g} style="width:560px;height:250px;display:flex;align-items:center;gap:28px;padding:24px 34px">
<div class="flag" style="font-size:96px">{fl}</div><div><div style="font-size:40px;color:#dfe7f5">{name} <span style="font-size:28px;color:var(--sub)">{label}</span></div>
<div class="num" style="font-size:104px;color:{col};line-height:1.05">{price}</div></div></div>''', a='pop')
h = A(0, 60, 120, '<div class="h2">같은 약 <span class="y">Mounjaro</span> · 4주 가격</div>')
h += tile(1, 60, 290, FL['us'], '미국', '약 147만', '정가', 'var(--r)', 4) if False else ''
h += tile(1, 60, 290, FL['us'], '미국', '147만', '정가(List)', 'var(--r)')
h += tile(2, 680, 290, FL['jp'], '일본', '4.8만', '보험 약가', 'var(--g)')
h += tile(3, 1300, 290, FL['kr'], '한국', '30만', '약국 평균', 'var(--y)')
h += tile(4, 60, 580, FL['fr'], '프랑스', '25만', '공시가', '#fff')
h += tile(4, 680, 580, FL['de'], '독일', '29만', '약국가', '#fff')
h += tile(4, 1300, 580, FL['uk'], '영국', '23만', 'NHS 가격', '#fff')
h += '<div class="meta">2.5mg · 4주 · 원화 환산 · 2026.12</div>'
add('0-1', 0, page(h, 'q00_2', 'shade2'), [0, '미국', '일본', '한국', '정도'])

h = A(0, 0, 150, '<div class="h2" style="width:1920px;text-align:center">같은 회사 · 같은 성분</div>')
h += A(1, 560, 300, '<div class="pill" style="background:var(--r);font-size:64px;padding:14px 48px;font-family:BH,N;font-weight:400">최대 수십 배 차이</div>', a='pop')
h += A(2, 330, 470, '<div class="card" style="font-size:56px;font-family:BH,N;text-align:center;width:560px">원가가 달라서?</div>', a='left')
h += A(2, 1030, 470, '<div class="card" style="font-size:56px;font-family:BH,N;text-align:center;width:560px">누가 정하나?</div>', a='right')
h += A(3, 0, 650, '<div class="h1 y" style="width:1920px;text-align:center;font-size:120px">가격은 왜 다를까?</div>', a='zoom')
add('0-2', 1, page(h), [0, '수십', '원가', '오늘은'])

# ---------------- PART 1 ----------------
h = A(0, 110, 230, '<div class="h1" style="font-size:118px">같은 <span class="y">마운자로</span>인데<br>한국은 왜 더 <span class="r">비쌀까?</span></div>', a='left')
h += A(1, 114, 560, '<div class="pill" style="background:#fff;color:#0b1324;font-size:46px">일본 · 미국 · 유럽으로 보는 일라이 릴리의 가격 전략</div>')
h += A(1, 118, 680, '<div style="font-size:40px;color:var(--sub)">경제 다큐 · 이라도시</div>')
add('1-1', 2, page(h, 'q01_1'), [0, '가격을'])

def worldmap(s_hi):
    base = ''.join(f'<path d="{d}"/>' for d in M['world']['base'])
    cols = {'410': '#ffd23f', '392': '#2fd38a', '840': '#ff4f5e', '250': '#4aa3ff', '276': '#4aa3ff', '826': '#4aa3ff'}
    hi = ''.join(f'<path d="{d}" fill="{cols[k]}" data-s="{s_hi}" data-a="fade"/>' for k, d in M['world']['hi'].items())
    return f'<svg width="1800" height="700" style="position:absolute;left:60px;top:150px"><g fill="#24365c" stroke="#0b1324" stroke-width="1">{base}</g><g stroke="#0b1324" stroke-width="1">{hi}</g></svg>'
c = M['world']['c']; ox, oy = 60, 150
def wpos(k, dx=0, dy=0): return int(c[k][0] + ox + dx), int(c[k][1] + oy + dy)
h = worldmap(0)
kx, ky = wpos('410'); jx, jy = wpos('392')
h += f'<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><path d="M{kx} {ky} Q {kx+40} {ky-140} {jx+20} {jy-10}" fill="none" stroke="#ffd23f" stroke-width="10" stroke-linecap="round" data-s="1" data-a="draw"/></svg>'
h += A(1, kx - 300, ky - 250, '<div class="pill" style="background:var(--y);color:#1a1300;font-size:52px;font-family:BH,N;font-weight:400">원정 처방?</div>', a='pop')
x, y = wpos('392'); h += A(2, x - 220, y + 70, '<div class="card" style="font-size:40px;padding:16px 26px">🇯🇵 싸다?</div>', a='pop')
x, y = wpos('840'); h += A(3, x - 200, y + 70, '<div class="card" style="font-size:40px;padding:16px 26px">🇺🇸 정가 ↑ · 직판 ↓</div>', a='pop')
x, y = wpos('276'); h += A(4, x - 260, y + 140, '<div class="card" style="font-size:40px;padding:16px 26px">🇪🇺 나라마다 다름</div>', a='pop')
h += part(1, '같은 약인데 가격은 왜 다를까?')
add('1-2', 3, page(h), [0, '원정', '일본만', '미국은', '유럽은'])

h = part(1, '오늘 볼 순서')
items = [('①', '누가 가격을 정하나', 'var(--b)'), ('②', '한국 vs 일본', 'var(--y)'), ('③', '미국의 숨은 가격', 'var(--r)'), ('④', '유럽 · 한국의 미래', 'var(--g)')]
for i, (n, t, col) in enumerate(items):
    x = 70 + (i % 2) * 900; y = 190 + (i // 2) * 330
    h += A(i, x, y, f'<div class="card" style="width:860px;height:290px;display:flex;align-items:center;gap:34px;border-color:{col}"><div class="num" style="font-size:130px;color:{col}">{n}</div><div class="h3" style="font-size:64px">{t}</div></div>', a='pop')
add('1-3', 4, page(h), [0, '한국', '미국', '마지막'])

h = A(0, 360, 130, '<img src="../img/irado_card.png" style="width:1200px;border-radius:30px;box-shadow:0 30px 80px rgba(0,0,0,.5)">', a='zoom')
h += A(1, 470, 760, '<div class="pill" style="background:#ff0033;font-size:60px;padding:16px 56px;font-family:BH,N;font-weight:400">▶ 구독</div>', a='pop')
h += A(1, 960, 760, '<div class="pill" style="background:#fff;color:#0b1324;font-size:60px;padding:16px 56px;font-family:BH,N;font-weight:400">👍 좋아요</div>', a='pop')
add('1-4', 5, page(h), [0, '구독'])

# 파트 제목 카드
def partcard(n, t, sub, img):
    h = A(0, 120, 330, f'<div class="pill" style="background:var(--r);font-family:BH,N;font-weight:400;font-size:60px;padding:10px 36px">PART {n}</div>', a='left')
    h += A(0, 120, 460, f'<div class="h1" style="font-size:110px">{t}</div>', a='left')
    h += A(0, 124, 640, f'<div style="font-size:48px;color:var(--sub)">{sub}</div>', a='left')
    return page(h, img)
add('P2', None, partcard(2, '마운자로를 만드는 회사', '일라이 릴리와 “가격을 정하는 사람들”', 'q08_2'), [0], dur=2.6)

# ---------------- PART 2 ----------------
h = part(2, '일라이 릴리')
h += A(0, 90, 170, '<div class="h1" style="font-size:110px">Eli Lilly <span class="sub" style="font-size:70px">and Company</span></div>', a='left')
h += A(1, 90, 340, '<span class="pill" style="background:var(--card2);border:3px solid var(--line)">1876년 설립</span> <span class="pill" style="background:var(--card2);border:3px solid var(--line);margin-left:16px">🇺🇸 미국 인디애나폴리스</span>')
for i, (t, col) in enumerate([('당뇨병', 'var(--b)'), ('항암', 'var(--r)'), ('면역질환', 'var(--g)')]):
    h += A(2, 90 + i * 420, 470, f'<div class="card" style="width:380px;text-align:center;font-family:BH,N;font-size:64px;border-color:{col};color:{col}">{t}</div>', a='pop')
h += A(3, 90, 680, '<div class="card" style="background:linear-gradient(90deg,#ffd23f,#ffb000);color:#1a1300;border:none;font-size:54px;font-weight:900">성장 엔진 ▶ <span style="font-family:BH,N;font-weight:400;font-size:68px">티르제파타이드</span></div>', a='left')
add('2-1', 6, page(h, 'q08_2'), [0, '1876|천팔백', '당뇨병', '성분이'])

h = part(2, '같은 성분, 다른 이름')
h += A(0, 90, 160, '<div class="card" style="display:inline-flex;align-items:center;gap:30px;padding:24px 40px"><span style="font-family:BH,N;font-size:66px">티르제파타이드</span><span class="arrow">=</span><span class="pill" style="background:var(--b);font-size:46px">GIP</span><span class="arrow">+</span><span class="pill" style="background:var(--g);font-size:46px">GLP-1</span></div>')
h += A(1, 90, 360, '<div class="h3">나라마다 <span class="y">이름 · 허가 범위</span>가 다르다</div>')
h += A(2, 90, 480, '<div class="card" style="width:1740px;display:flex;align-items:center;gap:40px"><span class="flag">🇺🇸</span><span class="h3" style="width:200px">미국</span><span style="font-size:46px">당뇨 → <b class="y">Mounjaro</b></span><span style="font-size:46px;margin-left:30px">비만 → <b class="bl">Zepbound</b></span></div>', a='left')
h += A(3, 90, 660, '<div class="card" style="width:1740px;display:flex;align-items:center;gap:40px"><span class="flag">🇰🇷</span><span class="h3" style="width:200px">한국</span><span style="font-size:46px"><b class="y">Mounjaro</b> 하나로 당뇨 + 체중 관리</span><span style="font-size:32px;color:var(--sub);margin-left:auto">일본은 비만용 Zepbound 따로</span></div>', a='left')
add('2-2', 7, page(h), [0, '나라마다', '미국에서는', '한국에서는'])

h = part(2, '약값은 누가 정할까?')
h += A(0, 0, 150, '<div class="h2" style="width:1920px;text-align:center">약값은 <span class="y">누가</span> 정할까?</div>')
st = [('제약사', '공급가', 'var(--b)'), ('정부', '보험 약가', 'var(--g)'), ('보험사 · PBM', '협상가', 'var(--p)'), ('약국 · 병원', '판매가', 'var(--o)'), ('환자', '실제 부담', 'var(--y)')]
steps = [1, 2, 3, 3, 4]
for i, (a_, b_, col) in enumerate(st):
    x = 60 + i * 368
    h += A(steps[i], x, 370, f'<div class="card" style="width:330px;height:300px;text-align:center;border-color:{col};display:flex;flex-direction:column;justify-content:center;gap:16px"><div style="font-size:44px;font-weight:900">{a_}</div><div class="num" style="font-size:58px;color:{col}">{b_}</div></div>', a='pop')
    if i < 4: h += A(steps[i + 1], x + 326, 470, '<div class="arrow" style="font-size:64px">▶</div>', a='fade')
h += A(4, 560, 730, '<div class="pill" style="background:var(--y);color:#1a1300;font-size:50px;font-family:BH,N;font-weight:400">어느 단계의 가격인가?</div>', a='pop')
add('2-3', 8, page(h), [0, '나라별로', '정부가', '보험사', '다섯'])

add('P3', None, partcard(3, '한국과 일본의 가격 차이', '보험 약가 vs 비급여 가격', 'q03_0'), [0], dur=2.6)

# ---------------- PART 3 ----------------
h = part(3, '🇰🇷 한국') + meta()
h += A(0, 80, 140, '<div class="h2">한국 <span class="sub" style="font-size:48px">2025년 8월 출시</span></div>')
h += A(1, 760, 152, f'<div class="pill" style="background:var(--r);font-size:46px">당뇨 · 비만 모두 비급여</div>{tag("보도")}', a='pop')
h += A(2, 80, 290, f'<div class="card" style="width:860px;height:320px"><div style="font-size:42px">회사 공급가 {tag("보도")}</div><div style="font-size:36px;margin-top:8px;color:var(--sub)">2.5mg</div><div class="num" style="font-size:88px;line-height:1.15">{cnt(278066,suf="원")}</div><div style="font-size:36px;color:var(--sub)">5mg 369,307원</div></div>', a='left')
h += A(3, 980, 290, f'<div class="card" data-glow="3" style="width:860px;height:320px;border-color:var(--y)"><div style="font-size:42px">약국 평균 판매가 {tag("보도")}</div><div style="font-size:36px;margin-top:8px;color:var(--sub)">2.5mg</div><div class="num y" style="font-size:88px;line-height:1.15">{cnt(298160,suf="원")}</div><div style="font-size:36px;color:var(--sub)">5mg 392,610원 · 2026.10 집계</div></div>', a='right')
h += A(4, 80, 640, '<div class="card" style="width:1760px;font-size:46px;display:flex;gap:24px;align-items:center"><span class="pill" style="background:var(--b);font-size:40px">회사</span>공급가 결정<span class="arrow" style="font-size:48px">▶</span><span class="pill" style="background:var(--o);font-size:40px">약국 · 병원</span>판매가를 각자 붙임</div>', a='left', o=5)
h += A(5, 80, 640, '<div class="card" style="width:1760px;font-size:46px">같은 시기에도 <span class="y">최저가 ↔ 평균</span> 차이 <span class="num r" style="font-size:64px">2만 원+</span></div>', a='left', o=6)
h += A(6, 80, 640, '<div class="warn" style="width:1760px">정부 기준 가격 없음 → <span class="y">회사 공급가 = 시장 가격의 바닥</span></div>', a='pop')
add('3-1', 9, page(h), [0, '비급여', '공급가는', '평균', '구조', '가장', '기준이'])

h = part(3, '🇰🇷 당뇨 급여 협상')
h += A(0, 80, 140, '<div class="h2">당뇨병 건강보험 적용, 어디까지 왔나</div>')
h += '<div class="abs" data-s="1" data-a="grow" style="left:330px;top:470px;width:1260px;height:10px;background:var(--line)"></div>'
tl = [('2025.12', '급여 적정성 인정', 'var(--g)', 1), ('2026.05', '약가 협상 결렬', 'var(--r)', 2), ('2026.06~', '재신청 · 재평가 중', 'var(--y)', 3)]
for i, (d, t, col, s) in enumerate(tl):
    x = 330 + i * 630
    h += A(s, x - 30, 445, f'<div style="width:60px;height:60px;border-radius:50%;background:{col};border:8px solid var(--bg)"></div>', a='pop')
    h += A(s, x - 200, 290, f'<div class="num" style="width:460px;text-align:center;font-size:72px;color:{col}">{d}</div>')
    h += A(s, x - 230, 540, f'<div class="card" style="width:460px;text-align:center;font-size:44px">{t}</div>')
h += A(4, 360, 720, f'<div class="pill" style="background:#fff;color:#0b1324;font-size:46px">정부 ↔ 회사, 원하는 가격이 달랐다</div>{tag("보도")}', a='pop')
add('3-2', 10, page(h), [0, 0.15, '결렬', '다시', '정부와'])

def qcard(n, t, sub=None):
    h = f'<div class="qcard" data-s="0" data-a="zoom"><div class="qn">{n}</div><div class="qt">{t}</div></div>'
    return h
h = qcard('Q1', '일본도 다이어트 목적은<br>건강보험이 안 되는데')
h += A(1, 250, 560, '<div class="h1" style="color:#c4001a;font-size:96px">왜 한국보다 쌀 수 있을까?</div>', a='pop')
add('3-3', 11, page(h), [0, '그런데'])

h = part(3, '🇯🇵 일본 · 보험 약가') + meta()
h += A(0, 80, 140, '<div class="h2">일본은 <span class="g">정부가</span> 보험 약가를 정한다</div>')
lst = [('비슷한 약 가격 + 개선 가산', 1), ('2023년 당뇨 약으로 등재', 2), ('외국 가격과 비교 · 조정', 3), ('정기적으로 다시 인하', 4)]
for i, (t, s) in enumerate(lst):
    h += A(s, 80, 280 + i * 130, f'<div class="card" style="width:780px;font-size:44px;padding:20px 30px"><span class="g num">{i+1}</span>  {t}</div>', a='left', o=7)
h += A(5, 920, 270, f'''<div class="card" style="width:920px;border-color:var(--g)"><div style="font-size:42px">보험 약가 2.5mg · 4주 <span class="pill" style="background:var(--r);font-size:34px;margin-left:10px">2026.8 −25%</span></div>
<div style="font-size:48px;color:var(--sub);margin-top:14px"><s>7,696엔</s> → <b style="color:#fff">5,772엔</b></div>
<div class="num g" style="font-size:130px;line-height:1.1">≈ 4.8만 원</div><div style="font-size:36px;color:var(--sub)">5mg 11,544엔 ≈ 9.6만 원 {tag("공식")}</div></div>''', a='pop', o=7)
h += A(7, 80, 270, '<div class="warn" style="width:1760px;font-size:50px">보험 약가 = <span class="y">보험 진료의 기준 가격</span><br>≠ 다이어트 목적으로 사는 가격</div>', a='pop')
h += A(8, 80, 560, '<div class="card" style="width:1760px;font-size:42px">참고 · 비만용 <b class="bl">Zepbound</b>는 따로 등재<br><span style="color:var(--sub)">원가를 따지는 다른 방식 · 고혈압 등 동반 질환 있는 비만만 엄격한 조건으로 보험</span></div>', a='left')
add('3-4', 12, page(h, 'q03_0'), [0, '기존', '등재', '외국', '정기적', '특례', '오만|5만', '다만', '참고로'])

# 자유진료 범위 막대: 0~50만 → 1300px
def xk(v): return 470 + v / 50 * 1300
h = part(3, '🇯🇵 일본 · 자유진료') + meta('4주 · 세금 포함 · 2026.12')
h += A(0, 80, 140, f'<div class="h2">다이어트 목적 = <span class="y">자유진료</span> <span style="font-size:48px">클리닉이 가격 결정</span>{tag("추정")}</div>')
for v in [0, 10, 20, 30, 40, 50]:
    h += A(1, xk(v) - 60, 560, f'<div style="width:120px;text-align:center;font-size:30px;color:var(--sub)">{v}만</div>')
h += A(1, 470, 300, '<div style="width:1300px;height:2px"></div>')
def rng(s, y, lab, a, b, col, txt):
    return A(s, 80, y, f'<div style="font-size:46px;width:360px">{lab}</div>') + \
        f'<div class="abs" data-s="{s}" data-a="grow" style="left:{xk(a)}px;top:{y-4}px;width:{xk(b)-xk(a)}px;height:70px;border-radius:35px;background:{col}"></div>' + \
        A(s, xk(a), y + 74, f'<div style="font-size:38px;font-weight:900;color:{col}">{txt}</div>')
h += rng(1, 290, '2.5mg', 7.3, 22.8, 'var(--g)', '7.3만 ~ 22.8만 원')
h += rng(2, 430, '5mg', 14.8, 45.7, 'var(--b)', '14.8만 ~ 45.7만 원')
h += f'<div class="abs" data-s="2" data-a="fade" style="left:{xk(29.8)}px;top:260px;width:0;height:300px;border-left:6px dashed var(--y)"></div>' + A(2, xk(29.8) - 140, 222, '<div style="font-size:30px;color:var(--y);font-weight:900">한국 약국 평균(2.5mg)</div>')
h += A(3, 80, 640, '<div class="card" style="width:1760px;font-size:44px">🗼 도쿄 · 클리닉 많음 + <span class="y">온라인 진료</span> → 가격 경쟁</div>', a='left', o=4)
h += A(4, 80, 640, '<div class="warn" style="width:1760px">보험 약가가 비급여 가격을 <span class="y">직접 정하지 않는다</span></div>', a='pop', o=5)
h += A(5, 80, 640, f'<div class="note" style="width:1760px">간접 영향 · 도매가가 보험 약가 기준 → <span class="y">가격의 바닥</span>{tag("분석")}</div>', a='pop')
add('3-5', 13, page(h), [0, '클리닉에', 0.25, '도쿄', '직접', '도매'])

def bar(s, y, lab, v, col, txt, maxv=35, x0=560, W=1200, rng_=None, glow=None):
    w = (v / maxv) * W; g = f' data-glow="{glow}"' if glow is not None else ''
    hh = A(s, 80, y, f'<div style="font-size:44px;width:470px;line-height:66px">{lab}</div>')
    if rng_:
        a, b = rng_; hh += f'<div class="abs" data-s="{s}" data-a="grow" style="left:{x0 + a/maxv*W}px;top:{y}px;width:{(b-a)/maxv*W}px;height:66px;border-radius:14px;background:{col};opacity:.9"></div>'
        hh += A(s, x0 + b / maxv * W + 20, y + 4, f'<div class="num" style="font-size:54px;color:{col}">{txt}</div>')
    else:
        hh += f'<div class="abs"{g} data-s="{s}" data-a="grow" style="left:{x0}px;top:{y}px;width:{w}px;height:66px;border-radius:14px;background:{col}"></div>'
        hh += A(s, x0 + w + 20, y + 4, f'<div class="num" style="font-size:54px;color:{col}">{txt}</div>')
    return hh
h = part(3, '정리 · 한국 vs 일본') + meta()
h += bar(0, 200, '🇰🇷 약국 평균', 29.8, 'var(--y)', '29.8만')
h += bar(0, 310, '🇯🇵 자유진료', 0, 'var(--b)', '7.3만~22.8만', rng_=(7.3, 22.8))
h += bar(0, 420, '🇯🇵 보험 약가', 4.8, 'var(--g)', '4.8만')
h += A(1, 80, 560, f'<div class="note" style="width:1760px;font-size:46px">일본이 싼 이유 = <span class="y">낮은 보험 약가(기준선)</span> + <span class="y">클리닉 경쟁</span>{tag("분석")}</div>', a='pop')
h += A(2, 80, 730, '<div class="warn" style="width:1760px;font-size:42px">2026.6 일본 정부 · 다이어트 목적 과도한 처방 자제 통지</div>', a='left')
add('3-6', 14, page(h), [0, '기준선', '다만'])

add('P4', None, partcard(4, '미국의 마운자로 가격', '정가 · 순가격 · PBM · 직접 판매', 'q04_2'), [0], dur=2.6)

# ---------------- PART 4 ----------------
h = part(4, '🇺🇸 미국 · 정가') + meta('4주 · 2026.12')
h += A(0, 80, 150, '<div class="h2">Mounjaro <span class="r">정가</span> <span style="font-size:48px;color:var(--sub)">List Price</span></div>')
h += A(1, 80, 300, f'<div class="num r" style="font-size:210px;line-height:1">약 $1,100</div>', a='zoom')
h += A(2, 90, 540, f'<div class="num" style="font-size:96px">≈ 147만 원 {tag("보도")}</div>', a='left')
h += A(3, 1180, 560, '<div class="pill" style="background:var(--card2);border:3px solid var(--line);font-size:44px">용량 상관없이 거의 같은 가격</div>', a='pop')
h += A(4, 80, 720, '<div class="warn" style="width:1760px;font-size:50px">그런데 이 정가를 <span class="y">그대로 내는 미국인은 많지 않다</span></div>', a='pop')
add('4-1', 15, page(h, 'q04_2'), [0, '정가는', '우리', '용량', '그런데'])

h = qcard('Q2', '약값은 만드는 데 드는<br><span style="color:#c4001a">원가</span>로 정해질까?').replace('data-s="0" data-a="zoom"', 'data-s="0" data-o="1" data-a="zoom"')
h += A(1, 0, 100, '<div class="h2" style="width:1920px;text-align:center">미국 약값의 <span class="y">두 가지 가격</span></div>')
h += A(2, 100, 260, '<div class="card" style="width:800px;height:380px;border-color:var(--r)"><div class="num r" style="font-size:84px">List Price</div><div class="h3" style="margin-top:6px">정가</div><div style="font-size:42px;color:var(--sub);margin-top:16px">회사가 공개하는<br>표시 가격</div></div>', a='left')
h += A(3, 1020, 260, '<div class="card" style="width:800px;height:380px;border-color:var(--g)"><div class="num g" style="font-size:84px">Net Price</div><div class="h3" style="margin-top:6px">순가격</div><div style="font-size:42px;color:var(--sub);margin-top:16px">할인 · 리베이트를 빼고<br>회사가 실제로 받는 돈</div></div>', a='right')
h += A(4, 420, 690, '<div class="pill" style="background:var(--y);color:#1a1300;font-size:54px;font-family:BH,N;font-weight:400">차이 = 원가가 아니라 협상</div>', a='pop')
add('4-2', 16, page(h), [0, '두 가지', '공개하는', '순가격', '협상에서'])

# 돈의 흐름
NODE = lambda s, x, y, t, col, sub='': A(s, x, y, f'<div class="card" style="width:300px;height:150px;text-align:center;border-color:{col};display:flex;flex-direction:column;justify-content:center;padding:10px"><div style="font-size:46px;font-weight:900">{t}</div><div style="font-size:28px;color:var(--sub)">{sub}</div></div>', a='pop', o=5)
h = part(4, '🇺🇸 돈의 흐름')
h += NODE(0, 80, 150, '릴리', 'var(--b)', '제약사') + NODE(0, 560, 150, '도매상', 'var(--line)') + NODE(0, 1040, 150, '약국', 'var(--o)') + NODE(0, 1520, 150, '환자', 'var(--y)')
h += NODE(1, 560, 560, 'PBM', 'var(--p)', '약제급여관리업체') + NODE(2, 1040, 560, '보험사', 'var(--g)', '고용주 포함')
SV = '<svg width="1920" height="1080" style="position:absolute;left:0;top:0;overflow:visible" data-s="{s}" data-o="5" data-a="fade"><defs><marker id="m{i}" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{c}"/></marker></defs><path d="{d}" fill="none" stroke="{c}" stroke-width="9" {da} marker-end="url(#m{i})"/></svg>'
def arr(s, i, d, c, dash=False): return SV.format(s=s, i=i, d=d, c=c, da='stroke-dasharray="22 14"' if dash else '')
h += arr(0, 1, 'M385 225 L548 225', '#4aa3ff') + arr(0, 2, 'M865 225 L1028 225', '#4aa3ff') + arr(0, 3, 'M1345 225 L1508 225', '#4aa3ff')
h += A(0, 380, 110, '<div style="font-size:32px;color:var(--b);font-weight:900">약 ▶</div>', o=5)
h += arr(0, 4, 'M1600 305 Q 1500 400 1300 310', '#ff9f43') + A(0, 1480, 380, '<div style="font-size:34px;color:var(--o);font-weight:900">본인부담 Copay</div>', o=5)
h += A(1, 560, 730, '<div class="card" style="width:520px;font-size:32px;border-color:var(--p);padding:14px 22px">보험 목록 결정<br>+ 제약사와 가격 흥정</div>', a='left', o=5)
h += arr(2, 5, 'M1028 640 L878 640', '#2fd38a') + arr(2, 6, 'M720 548 Q 900 420 1080 318', '#2fd38a') + A(2, 760, 460, '<div style="font-size:30px;color:var(--g);font-weight:900">약값 상환</div>', o=5)
h += A(2, 1390, 560, '<div class="pill" style="background:var(--p);font-size:38px">3대 PBM ≈ 처방 80%</div>' + tag('공식'), a='pop', o=5)
h += arr(3, 7, 'M230 310 L230 600 Q230 650 290 650 L548 650', '#ff4f5e', True) + A(3, 110, 760, '<div class="pill" style="background:var(--r);font-size:40px">리베이트 (판매 후 환급)</div>', a='pop', o=5)
h += A(4, 1140, 780, '<div class="pill" style="background:#fff;color:#0b1324;font-size:40px">정가 ↑ 유지 · 실제 수령액 ↓</div>', a='pop', o=5)
h += A(5, 170, 170, '<div class="card" style="width:720px;height:560px;text-align:center"><div style="font-size:44px">마트 가격표</div><div class="num" style="font-size:180px;line-height:1.3">₩10,000</div><div style="font-size:44px;color:var(--sub)">계산은 모두 똑같이</div></div>', a='pop')
h += A(5, 1000, 230, '<div class="card" style="width:760px;border-color:var(--g);font-size:46px">큰손 고객(보험사 쪽)<br><span class="g">계산 뒤 일부를 몰래 환급</span></div>', a='right')
h += A(6, 1000, 500, '<div class="warn" style="width:760px;font-size:46px">보험 없는 환자<br><span class="y">가격표 그대로 계산</span></div>', a='right')
add('4-3', 17, page(h), [0, '약제', '세', '리베이트', '정가는', '마트로', '문제는'])

h = part(4, '🇺🇸 환자가 실제로 내는 돈') + meta('월(4주) 기준 · 2026.12')
pc = [('상업보험 + 당뇨', '$25', '절약카드 최저', 'var(--g)', '공식', 1), ('보험 없음 · 비보장', '정가 수준', '≈ 147만 원', 'var(--r)', '보도', 2), ('메디케어 (2026.7~)', '$50', '비만약 임시 프로그램', 'var(--b)', '보도', 4)]
for i, (a_, b_, c_, col, tg, s) in enumerate(pc):
    h += A(s, 80 + i * 600, 170, f'<div class="card" style="width:560px;height:450px;border-color:{col};text-align:center;display:flex;flex-direction:column;justify-content:center;gap:12px"><div style="font-size:42px">{a_}</div><div class="num" style="font-size:120px;color:{col}">{b_}</div><div style="font-size:36px;color:var(--sub)">{c_}{tag(tg)}</div></div>', a='pop')
h += A(3, 80, 680, '<div class="card" style="width:1760px;font-size:44px">회사 보험 중 <span class="y">비만 목적 보장</span>은 아직 <span class="r">일부</span></div>', a='left')
add('4-4', 18, page(h), [0, '회사', '없거나', '일부', '메디케어'])

h = qcard('Q3', '비싼 약이 왜<br><span style="color:#c4001a">직접 판매</span>에서는 싸질까?').replace('data-s="0" data-a="zoom"', 'data-s="0" data-o="1" data-a="zoom"')
h += A(1, 80, 120, '<div class="h2"><span class="bl">LillyDirect</span> <span style="font-size:46px">PBM 없이 직접 판매 · Zepbound</span></div>', o=6)
h += bar(1, 300, '정가 (4주)', 1086, 'var(--r)', '$1,086', maxv=1200, W=1050).replace('data-s="1"', 'data-s="1" data-o="6"')
h += bar(2, 420, '직판 2.5mg', 299, 'var(--g)', '$299 ≈ 39.5만', maxv=1200, W=1050).replace('data-s="2"', 'data-s="2" data-o="6"')
h += bar(2, 540, '직판 5mg', 399, 'var(--g)', '$399 ≈ 52.8만', maxv=1200, W=1050).replace('data-s="2"', 'data-s="2" data-o="6"')
h += A(3, 1240, 410, f'<div class="pill" style="background:var(--y);color:#1a1300;font-size:52px;font-family:BH,N;font-weight:400">정가의 1/3 이하</div>{tag("보도")}', a='pop', o=6)
h += A(4, 80, 700, '<div class="card" style="font-size:40px;display:inline-block">2025.11 미국 정부와 약가 인하 합의 · 2026.2 TrumpRx</div>', a='left', o=6)
h += A(5, 80, 700, f'<div class="card" style="font-size:40px;display:inline-block;margin-left:1180px;border-color:var(--r)">2026 3분기 미국 실제 가격 <span class="num r" style="font-size:56px">−7%</span>{tag("공식")}</div>', a='pop', o=6)
h += A(6, 0, 330, '<div class="h1" style="width:1920px;text-align:center;font-size:100px">미국 정가 = <span class="y">협상의 출발점</span></div>', a='zoom')
add('4-5', 19, page(h), [0, 0.03, '이백|299', '삼분의|3분의', '합의', '칠|7', '출발점'])

add('P5', None, partcard(5, '유럽은 어떻게 다를까?', '프랑스 · 독일 · 영국', 'q05_1'), [0], dur=2.6)

# ---------------- PART 5 ----------------
base = ''.join(f'<path d="{d}"/>' for d in M['eu']['base'])
hi = ''.join(f'<path d="{M["eu"]["hi"][k]}" fill="{c_}" data-s="2" data-a="fade"/>' for k, c_ in [('250', '#4aa3ff'), ('276', '#ffd23f'), ('826', '#ff4f5e')])
h = f'<svg width="1100" height="760" style="position:absolute;left:760px;top:130px"><g fill="#24365c" stroke="#0b1324" stroke-width="1.5">{base}</g><g stroke="#0b1324" stroke-width="1.5">{hi}</g></svg>'
ce = M['eu']['c']
for k, lab in [('250', '🇫🇷 프랑스'), ('276', '🇩🇪 독일'), ('826', '🇬🇧 영국')]:
    h += A(2, int(ce[k][0] + 760 - 120), int(ce[k][1] + 130 - 30), f'<div class="pill" style="background:rgba(11,19,36,.85);border:3px solid #fff;font-size:36px">{lab}</div>', a='pop')
h += part(5, '유럽')
h += A(0, 80, 260, '<div class="h1" style="font-size:96px">유럽은<br><span class="y">하나의 약가 제도</span>가<br>아니다</div>', a='left')
add('5-1', 20, page(h), [0, 0.5, '세'])

h = part(5, '🇫🇷 프랑스') + meta()
h += A(0, 80, 140, '<div class="h2">정부가 평가 → 협상 → <span class="y">관보 공시</span></div>')
for i, (t, s) in enumerate([('HAS 치료 가치 평가', 1), ('CEPS 가격 협상', 1), ('관보 공시', 1)]):
    h += A(s, 80 + i * 600, 270, f'<div class="card" style="width:540px;text-align:center;font-size:44px">{t}</div>', a='pop')
h += A(2, 80, 440, f'<div class="card" style="width:900px;height:280px;border-color:var(--b)"><div style="font-size:40px">2.5mg 펜 1개 = 4주 {tag("공식")}</div><div class="num" style="font-size:110px">€176.10</div><div class="num bl" style="font-size:60px">≈ 25.1만 원 <span style="font-size:36px;color:var(--sub)">5mg €237.68 ≈ 33.9만</span></div></div>', a='left')
h += A(3, 1020, 440, f'<div class="note" style="width:820px;height:280px;font-size:44px">2026.6.15~ 비만도<br>조건부 보험 적용{tag("공식")}<div style="font-size:32px;color:var(--sub);margin-top:10px">BMI 35+동반질환 · BMI 40+</div></div>', a='right')
h += A(4, 1180, 780, '<div class="pill" style="background:var(--g);color:#06210f;font-size:46px">보험이 약값의 65% 부담</div>', a='pop')
add('5-2', 21, page(h, 'q05_1'), [0, '평가', '실렸', '유월|6월', '65|육십오'])

h = part(5, '🇩🇪 독일') + meta()
h += A(0, 80, 140, '<div class="h2">체중 감량 목적 = <span class="r">공적보험 법적 제외</span></div>')
h += A(2, 80, 300, f'<div class="card" style="width:900px;height:300px;border-color:var(--y)"><div style="font-size:40px">약국가 2.5mg · 4주 {tag("보도")}</div><div class="num" style="font-size:110px">€206.02</div><div class="num y" style="font-size:60px">≈ 29.4만 원 <span style="font-size:34px;color:var(--sub)">5mg €277.60 ≈ 39.6만</span></div></div>', a='left')
h += A(3, 1020, 300, '<div class="card" style="width:820px;height:300px;text-align:center"><div style="font-size:42px">🇰🇷 한국 약국 평균</div><div class="num y" style="font-size:110px">29.8만</div><div class="pill" style="background:var(--y);color:#1a1300;font-size:40px">거의 같다</div></div>', a='right')
h += A(4, 80, 660, f'<div class="card" style="width:1100px;font-size:42px">당뇨 보험가 · <span class="y">협상 가격 비공개</span> (릴리가 첫 사례){tag("보도")}</div>', a='left')
h += A(5, 1240, 660, '<div class="pill" style="background:var(--r);font-size:50px">+ 9% 추가 할인</div>', a='pop')
add('5-3', 22, page(h, 'q06_1'), [0, '법으로', '206|이백육', '한국과', '비공개', '9|구'])

h = part(5, '🇬🇧 영국') + meta('2025.9.1 인상 · 4주')
h += A(0, 80, 140, f'<div class="h2">NHS 정가 <span class="r">크게 인상</span>{tag("공식")}</div>')
h += A(1, 80, 280, '<div class="card" style="width:560px;text-align:center"><div style="font-size:40px">2.5mg</div><div class="num" style="font-size:64px"><span class="sub"><s>£92</s></span> → <span class="r">£133</span></div><div class="num" style="font-size:44px">≈ 22.7만 원</div></div>', a='pop', o=4)
h += A(1, 680, 280, '<div class="card" style="width:560px;text-align:center"><div style="font-size:40px">5mg</div><div class="num" style="font-size:64px"><span class="sub"><s>£92</s></span> → <span class="r">£180</span></div><div class="num" style="font-size:44px">≈ 30.8만 원</div></div>', a='pop', o=4)
h += A(2, 1280, 280, '<div class="card" style="width:560px;text-align:center;border-color:var(--r)"><div style="font-size:40px">최고 용량</div><div class="num" style="font-size:64px"><span class="sub"><s>£122</s></span> → <span class="r">£330</span></div><div class="num r" style="font-size:44px">약 2.7배</div></div>', a='pop', o=4)
h += A(3, 80, 560, '<div class="card" style="width:1760px;font-size:42px">릴리 설명 · 처음엔 <span class="y">유럽 평균보다 훨씬 낮게</span> → 나라 간 가격 맞추기</div>', a='left', o=4)
h += A(4, 80, 290, '<div class="note" style="width:860px;height:300px;font-size:50px">NHS 환자<br><span style="font-size:40px">기존 할인가로 보호</span></div>', a='left')
h += A(4, 980, 290, '<div class="warn" style="width:860px;height:300px;font-size:50px">개인 처방 환자<br><span style="font-size:40px">인상 부담 · 온라인 약국 2.5mg £144~180</span></div>', a='right')
h += A(5, 80, 630, '<div class="card" style="width:1760px;font-size:42px">NICE · 비만 환자에게 <span class="y">12년에 걸쳐</span> 단계적 보급</div>', a='left', o=6)
h += A(6, 0, 640, '<div class="h2" style="width:1920px;text-align:center">한 나라 안에 <span class="y">가격이 두 개</span></div>', a='zoom')
add('5-4', 23, page(h, 'q07_1'), [0, '92|구십이', '세', '설명', 'NHS', '십이|12', '두'])

h = part(5, '국제 참조가격')
h += A(0, 80, 140, f'<div class="h2">왜 정가를 비슷하게 맞출까?{tag("분석")}</div>')
cx, cy = 560, 520
h += A(1, cx - 140, cy - 70, '<div class="card" style="width:280px;height:140px;text-align:center;font-size:52px;font-family:BH,N;border-color:var(--y)">A국 약값</div>', a='pop')
for i, (dx, dy, t) in enumerate([(-380, -170, 'B국'), (-380, 170, 'C국'), (330, -170, 'D국')]):
    h += A(1, cx + dx - 90, cy + dy - 50, f'<div class="card" style="width:180px;text-align:center;font-size:44px;padding:16px">{t}</div>', a='pop')
h += f'<svg width="1920" height="1080" style="position:absolute;left:0;top:0" data-s="1" data-a="fade"><g stroke="#ffd23f" stroke-width="8" fill="none"><path d="M{cx-290} {cy-150} L{cx-150} {cy-60}"/><path d="M{cx-290} {cy+150} L{cx-150} {cy+60}"/><path d="M{cx+250} {cy-150} L{cx+140} {cy-60}"/></g></svg>'
h += A(1, cx - 260, cy + 260, '<div style="font-size:38px;color:var(--y);font-weight:900">다른 나라 가격을 참고</div>')
h += A(2, 1080, 280, '<div class="card" style="width:760px;font-size:42px;border-color:var(--r)">🇺🇸 최혜국 약가(MFN)<br><span style="color:var(--sub);font-size:36px">선진국 가격 기준으로 인하 압박</span></div>', a='right')
h += A(3, 1080, 500, '<div class="card" style="width:760px;font-size:42px">정가는 비슷하게<br><span class="y">할인은 비공개로</span></div>', a='right')
h += A(4, 1080, 700, '<div class="card" style="width:760px;font-size:40px">비싼 나라 먼저 출시<br><span class="y">싼 나라는 늦게</span></div>', a='right')
h += A(5, 80, 780, '<div class="pill" style="background:#3a1420;border:3px solid var(--r);font-size:36px">릴리 공식 입장 아님 · 하나의 해석</div>', a='pop')
add('5-5', 24, page(h), [0, '참고해', '최혜국', '비공개', '먼저', '공식적으로'])

add('P6', None, partcard(6, '가격 비교의 함정', '같은 기준으로 한 표에', 'q09_0'), [0], dur=2.6)

# ---------------- PART 6 ----------------
h = part(6, '약값의 네 단계')
h += A(0, 80, 130, '<div class="h2">약값에는 <span class="y">네 단계</span>가 있다</div>')
stg = [('① 표시가격 (정가)', '회사가 발표', 'var(--r)'), ('② 건강보험 약가', '정부가 결정', 'var(--g)'), ('③ 실제 공급가', '대부분 비공개', 'var(--p)'), ('④ 환자 최종 부담', '마지막에 내는 돈', 'var(--y)')]
for i, (a_, b_, col) in enumerate(stg):
    h += A(i + 1, 80 + i * 440, 600 - i * 110, f'<div class="card" style="width:410px;height:{200 + i*110}px;border-color:{col}"><div style="font-size:42px;font-weight:900;color:{col}">{a_}</div><div style="font-size:34px;color:var(--sub);margin-top:8px">{b_}</div></div>', a='growy')
h += A(5, 1180, 150, '<div class="pill" style="background:#fff;color:#0b1324;font-size:46px">넷은 서로 다른 숫자</div>', a='pop')
add('6-1', 25, page(h), [0, '발표', '정부가', '넘기는', '마지막', '서로'])

# 종합표 (막대)
rows = [('🇰🇷 약국 평균', '비급여', 29.8, '29.8만', '39.3만', 'var(--y)', None, '보도'),
        ('🇰🇷 회사 공급가', '', 27.8, '27.8만', '36.9만', '#d9b84a', None, '보도'),
        ('🇯🇵 보험 약가', '당뇨', 4.8, '4.8만', '9.6만', 'var(--g)', None, '공식'),
        ('🇯🇵 자유진료', '클리닉', 0, '7.3~22.8만', '14.8~45.7만', 'var(--g)', (7.3, 22.8), '추정'),
        ('🇺🇸 정가', 'Mounjaro', 40, '약 147만', '약 147만', 'var(--r)', None, '보도'),
        ('🇺🇸 직접 판매', 'Zepbound', 39.5, '39.5만', '52.8만', '#ff8a94', None, '보도'),
        ('🇫🇷 공시가', '', 25.1, '25.1만', '33.9만', 'var(--b)', None, '공식'),
        ('🇩🇪 약국가', '', 29.4, '29.4만', '39.6만', 'var(--b)', None, '보도'),
        ('🇬🇧 NHS 가격', '', 22.7, '22.7만', '30.8만', 'var(--b)', None, '공식'),
        ('🇬🇧 개인 약국', '', 0, '24.6~30.8만', '29.1~35.9만', 'var(--b)', (24.6, 30.8), '보도')]
h = part(6, '종합 비교 · 원화 환산') + meta('4주분 · 2026.12')
h += A(0, 560, 112, '<div style="font-size:30px;color:var(--sub);font-weight:900">2.5mg ▶</div>') + A(0, 1660, 112, '<div style="font-size:30px;color:var(--sub);font-weight:900">5mg</div>')
X0, Wd, MX = 560, 900, 40
glow = {0: 5, 7: 5, 6: 6, 8: 6, 2: 7, 3: 7}
for i, (lab, sub, v, t25, t5, col, rg, tg) in enumerate(rows):
    y = 150 + i * 64; s = 1 + i // 2
    gl = glow.get(i)
    h += A(s, 60, y, f'<div style="font-size:38px;width:490px;line-height:60px;white-space:nowrap">{lab} <span style="font-size:26px;color:var(--sub)">{sub}</span></div>', a='left')
    if rg:
        a_, b_ = rg
        h += f'<div class="abs" data-s="{s}" data-a="grow" style="left:{X0 + a_/MX*Wd}px;top:{y+6}px;width:{(b_-a_)/MX*Wd}px;height:50px;border-radius:10px;background:{col}"></div>'
        end = X0 + b_ / MX * Wd
    else:
        w = v / MX * Wd
        h += f'<div class="abs" data-s="{s}" data-a="grow" style="left:{X0}px;top:{y+6}px;width:{w}px;height:50px;border-radius:10px;background:{col}"></div>'
        end = X0 + w
        if i == 4: h += A(s, end - 30, y - 4, '<div class="num" style="font-size:56px;color:#fff">≫</div>')
    gg = f' data-glow="{gl}"' if gl is not None else ''
    lx = X0 + 14 if i == 4 else end + 16; lc = '#2a0006' if i == 4 else col
    h += A(s, lx, y + 2, f'<div class="num"{gg} style="font-size:44px;color:{lc};padding:0 10px;border-radius:10px">{t25}</div>')
    h += A(s, 1560, y + 6, f'<div style="font-size:36px;font-weight:900;width:330px;text-align:right">{t5}<span class="tag {dict(공식="t-off",보도="t-rep",추정="t-est")[tg]}" style="font-size:20px">{tg}</span></div>')
h += A(8, 360, 360, '<div class="pill" style="background:var(--y);color:#1a1300;font-size:84px;font-family:BH,N;font-weight:400;padding:24px 70px;box-shadow:0 20px 70px rgba(0,0,0,.7)">한국 ≈ 독일 · 튀는 건 일본</div>', a='zoom')
h += A(1, 60, 806, f'<div style="font-size:24px;color:var(--sub);width:1800px">{FX} · 실제 공급가 · 순가격 · 비공개 할인 = 공개 자료 없음</div>')
add('6-2', 26, page(h), [0, 0.06, 0.1, 0.14, 0.18, '독일', '프랑스', '튀는', '그러니까'])

h = part(6, '비교할 때 확인할 것')
h += A(0, 80, 140, '<div class="card" style="font-size:50px;display:inline-block">뉴스 · “🇯🇵 몇만 원 vs 🇰🇷 30만 원”</div>')
h += A(1, 80, 300, '<div class="h2">그 가격, <span class="g">보험 약가</span>? <span class="o">병원 판매가</span>?</div>', a='pop')
h += A(2, 80, 450, '<div class="warn" style="font-size:40px;width:860px">🇯🇵 보험 약가 ≠ 비급여 가격</div>', a='left', o=4)
h += A(3, 980, 450, '<div class="warn" style="font-size:40px;width:860px">🇺🇸 정가 ≠ 실제 거래 가격</div>', a='right', o=4)
ck = ['같은 용량', '4주분', '같은 제품 형태', '보험 여부 구분', '기준일 · 환율']
for i, t in enumerate(ck):
    h += A(4, 80 + (i % 3) * 590, 440 + (i // 3) * 170, f'<div class="card" style="width:560px;font-size:46px;border-color:var(--g)"><span class="g">✔</span> {t}</div>', a='pop')
add('6-3', 27, page(h), [0, '보험', '일본', '미국', '같은'])

add('P7', None, partcard(7, '릴리는 왜 나라별로 가격을 다르게 정할까?', '공개 자료로 확인되는 네 가지 이유', 'q08_2'), [0], dur=2.8)

# ---------------- PART 7 ----------------
h = qcard('Q4', '같은 약, 나라마다 다른 가격<br><span style="color:#c4001a">합리적일까?</span>').replace('data-s="0" data-a="zoom"', 'data-s="0" data-o="1" data-a="zoom"')
for i, (t, col) in enumerate([('보험 제도', 'var(--b)'), ('구매력', 'var(--g)'), ('경쟁', 'var(--o)'), ('정부 협상', 'var(--p)')]):
    h += A(1, 80 + i * 450, 360, f'<div class="card" style="width:410px;height:300px;text-align:center;border-color:{col};display:flex;flex-direction:column;justify-content:center"><div class="num" style="font-size:110px;color:{col}">{i+1}</div><div class="h3">{t}</div></div>', a='pop')
h += A(1, 0, 180, '<div class="h2" style="width:1920px;text-align:center">공개 자료로 확인되는 이유 <span class="y">4가지</span></div>')
add('7-1', 28, page(h), [0, '공개'])

h = part(7, '이유 ① 보험 제도')
rw = [('🇺🇸', '민간 보험 · PBM이 협상', 1), ('🇯🇵🇫🇷', '정부가 보험 약가 결정', 2), ('🇩🇪', '비만 목적은 법으로 보험 제외', 3), ('🇰🇷', '비급여 = 회사 공급가 + 약국 자율', 4)]
for i, (f, t, s) in enumerate(rw):
    h += A(s, 80, 150 + i * 135, f'<div class="card" style="width:1760px;display:flex;align-items:center;gap:30px;padding:16px 30px"><span class="flag" style="font-size:64px;width:170px">{f}</span><span style="font-size:48px">{t}</span></div>', a='left')
h += A(5, 80, 720, f'<div class="note" style="width:1760px;font-size:46px">정부가 협상 테이블에 앉을수록 <span class="y">가격이 낮아지는 경향</span>{tag("분석")}</div>', a='pop')
add('7-2', 29, page(h), [0, 0.02, '일본과', '독일은', '한국은', '테이블'])

h = part(7, '이유 ② 구매력')
h += A(0, 80, 140, '<div class="h2">같은 <span class="y">30만 원</span>, 나라마다 무게가 다르다</div>')
h += A(1, 200, 330, '<div class="card" style="width:640px;height:360px;text-align:center;display:flex;flex-direction:column;justify-content:center"><div style="font-size:44px">소득이 높은 나라</div><div class="num g" style="font-size:150px">가볍게</div></div>', a='pop')
h += A(1, 1080, 330, '<div class="card" style="width:640px;height:360px;text-align:center;display:flex;flex-direction:column;justify-content:center;border-color:var(--r)"><div style="font-size:44px">소득이 낮은 나라</div><div class="num r" style="font-size:150px">무겁게</div></div>', a='pop')
h += A(2, 80, 740, f'<div class="card" style="width:1760px;font-size:44px">나라별로 <span class="y">감당할 수 있는 수준</span>을 따져 가격 전략{tag("분석")}</div>', a='left')
add('7-3', 30, page(h), [0, '소득', '제약회사는'])

h = part(7, '이유 ③ 경쟁') + meta('한국 · 2026')
h += A(1, 80, 160, f'<div class="card" style="width:860px;height:360px;text-align:center;display:flex;flex-direction:column;justify-content:center"><div style="font-size:46px">비슷한 약(위고비) 한국 가격</div><div class="num r" style="font-size:120px">최대 −42%</div><div style="font-size:34px;color:var(--sub)">인하 {tag("보도")}</div></div>', a='pop')
h += A(2, 980, 160, f'<div class="card" style="width:860px;height:360px;text-align:center;display:flex;flex-direction:column;justify-content:center"><div style="font-size:46px">국산 비만 치료제 출시</div><div class="num y" style="font-size:96px">129,800원</div><div style="font-size:34px;color:var(--sub)">첫 4주 공급가 · 2026.10 {tag("보도")}</div></div>', a='pop')
h += A(3, 80, 600, '<div class="note" style="width:1760px;font-size:48px">대체할 약 ↑ → <span class="y">높은 가격 유지가 어려워진다</span></div>', a='left')
add('7-4', 31, page(h), [0, '인하', '국산', '대체'])

h = part(7, '이유 ④ 정부와의 협상')
h += A(0, 80, 140, '<div class="h2">신약 가격에 반영되는 것</div>')
fm = [('연구개발', 'var(--b)'), ('치료 효과', 'var(--g)'), ('기존 약 비교', 'var(--o)'), ('보험 재정 영향', 'var(--p)')]
for i, (t, col) in enumerate(fm):
    h += A(1 + i, 80 + i * 450, 290, f'<div class="card" style="width:410px;text-align:center;font-size:48px;border-color:{col}">{t}</div>', a='pop', o=5)
h += A(5, 80, 270, '<div class="warn" style="width:1760px;font-size:48px">릴리의 나라별 공급가 · 할인 · 리베이트<br><span class="y">공개 자료 없음</span></div>', a='pop')
h += A(6, 80, 560, '<div class="card" style="width:1760px;font-size:46px">→ 소비자 가격만으로 <span class="r">어디서 더 남기는지 단정할 수 없다</span></div>', a='left')
add('7-5', 32, page(h), [0, '연구', '치료', '비교', '재정', '덧붙일', '그래서'])

add('P8', None, partcard(8, '한국 가격은 앞으로 내려갈까?', '가격을 움직일 변수 네 가지', 'q01_1'), [0], dur=2.6)

# ---------------- PART 8 ----------------
h = qcard('Q5', '회사가 공급가를 낮추면<br>약국 가격도 <span style="color:#c4001a">똑같이</span> 내려갈까?')
h += A(1, 260, 640, '<div class="pill" style="background:#1a1300;color:var(--y);font-size:50px;font-family:BH,N;font-weight:400;padding:14px 44px">비급여 · 반드시 그렇지는 않다</div>', a='pop')
add('8-1', 33, page(h), [0, '반드시'])

h = part(8, '앞으로의 변수') + meta('2026.12 기준 · 보도')
vv = [('①', '당뇨 급여 재평가', '이르면 2027 상반기 거론 · 비만은 별개', 'var(--g)'), ('②', '경쟁 약 인하 · 새 약 출시', '대체약 증가', 'var(--o)'), ('③', '비급여 진료비 보고', '정부 모니터링', 'var(--b)'), ('④', '12.24~ 비대면 처방 불가', '비만 치료제', 'var(--r)')]
for i, (n, t, s_, col) in enumerate(vv):
    h += A(1 + i, 80 + (i % 2) * 900, 140 + (i // 2) * 260, f'<div class="card" style="width:860px;height:230px;border-color:{col}"><div style="font-size:52px;font-weight:900"><span class="num" style="color:{col}">{n}</span> {t}</div><div style="font-size:36px;color:var(--sub);margin-top:12px">{s_}</div></div>', a='pop', o=6)
h += A(5, 80, 680, '<div class="card" style="width:1760px;font-size:46px;text-align:center">언제 · 얼마나 내릴지 = <span class="y">아직 단정 어려움</span></div>', a='pop', o=6)
h += A(6, 80, 230, '<div class="warn" style="width:1760px;font-size:52px">해외에서 사 오기<br><span style="font-size:44px">정상 처방 약만 · 정해진 범위 안에서 반입</span><br><span class="y">다시 파는 것은 불법</span></div>', a='zoom')
add('8-2', 34, page(h), [0, '첫째', '둘째', '셋째', '넷째', '하지만', '해외'])

# ---------------- PART 9 ----------------
h = ''
for i, (t, col) in enumerate([('보험 제도', 'var(--b)'), ('정부 협상력', 'var(--g)'), ('유통 구조', 'var(--o)'), ('경쟁', 'var(--p)')]):
    h += A(0, 80 + i * 450, 180, f'<div class="card" style="width:410px;text-align:center;font-size:52px;font-family:BH,N;border-color:{col}">{t}</div>', a='pop', o=2)
h += A(0, 0, 400, '<div class="h2" style="width:1920px;text-align:center">가격 차이 = <span class="r">원가</span>가 아니라 <span class="y">구조</span></div>', o=1)
h += A(1, 120, 360, '<div class="card" style="width:780px;height:300px;text-align:center;display:flex;flex-direction:column;justify-content:center;border-color:var(--b)"><div class="h2">시장에</div><div class="h2 bl">맡길까?</div></div>', a='left', o=3)
h += A(1, 920, 450, '<div class="num" style="font-size:80px">vs</div>', o=3)
h += A(1, 1020, 360, '<div class="card" style="width:780px;height:300px;text-align:center;display:flex;flex-direction:column;justify-content:center;border-color:var(--r)"><div class="h2">정부가</div><div class="h2 r">더 관리할까?</div></div>', a='right', o=3)
h += A(2, 560, 720, '<div class="pill" style="background:var(--y);color:#1a1300;font-size:50px">💬 댓글로 생각을 남겨 주세요</div>', a='pop', o=3)
h += A(3, 410, 110, '<img src="../img/irado_card.png" style="width:1100px;border-radius:26px">', a='zoom')
h += A(3, 160, 700, '<div style="width:1600px;text-align:center;font-size:34px;color:var(--sub);line-height:1.5">의학적 조언이 아닙니다 · 처방과 용량은 반드시 의사와 상의하세요<br>가격 · 제도는 바뀔 수 있습니다 · 협찬 아님 · 2026.12 기준</div>')
add('9-1', 35, page(h), [0, '그렇다면', '댓글', '지금까지'])

json.dump(SC, open('spec.json', 'w'), ensure_ascii=False, indent=0)
print(len(SC), 'scenes')
