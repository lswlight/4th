"""쇼츠 장면(세로 1080x1920) HTML 만들기 → s/*.html, spec.json"""
import json
CSS = '''<link rel="stylesheet" href="../../web/base.css"><style>
html,body{width:1080px;height:1920px}
#stage{background:radial-gradient(1200px 1400px at 50% 30%,#1b2d55 0%,#0b1324 65%)}
.hd{position:absolute;left:0;right:0;text-align:center;font-family:BH,N;paint-order:stroke fill;-webkit-text-stroke:14px #000;text-shadow:0 8px 0 rgba(0,0,0,.6)}
.meta2{position:absolute;left:0;right:0;top:400px;text-align:center;font-size:30px;color:var(--sub)}
.ch{position:absolute;left:0;right:0;bottom:120px;text-align:center;font-size:40px;font-weight:900;paint-order:stroke fill;-webkit-text-stroke:8px #000}
.pc{position:absolute;left:70px;right:70px;background:var(--card);border:4px solid var(--line);border-radius:36px;padding:30px 44px;box-shadow:0 24px 60px rgba(0,0,0,.5)}
.pc .lb{font-size:48px;font-weight:900;display:flex;align-items:center;gap:18px}
.pc .lb .flag{font-size:70px}
.pc .v{font-family:BH,N;font-size:170px;line-height:1.05;margin-top:6px}
.pc .v small{font-size:90px}
.tag{font-size:30px}
.stamp{position:absolute;font-family:BH,N;font-size:150px;color:#fff;background:var(--r);padding:6px 50px;border-radius:30px;transform:rotate(-6deg);box-shadow:0 20px 50px rgba(0,0,0,.5)}
.big{font-family:BH,N;font-size:110px;line-height:1.15;text-align:center;position:absolute;left:0;right:0}
.row3{position:absolute;left:60px;right:60px;height:205px;display:flex;align-items:center;gap:26px;background:var(--card);border:4px solid var(--line);border-radius:32px;padding:0 36px}
.row3 .flag{font-size:96px}.row3 .t{font-size:58px;font-weight:900;line-height:1.25}
</style>'''
HEAD = ('<div class="hd" style="top:130px;font-size:104px;color:#fff">같은 마운자로인데</div>'
        '<div class="hd" style="top:250px;font-size:118px;color:var(--y)">한국만 왜 비쌀까?</div>'
        '<div class="meta2">2.5mg · 4주분 · 원화 환산 · 2026.12 기준</div>'
        '<div class="ch">이라도시 | 재테크 일상</div>')
def page(body):
    return f'<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body><div id="stage"><div class="grid"></div>{HEAD}{body}</div><script src="../../web/anim.js"></script></body></html>'
def A(s, html, a='pop', o=None, style=''):
    oo = f' data-o="{o}"' if o is not None else ''
    if style: html = f'<div style="{style}">{html}</div>'
    i = html.index(' ')   # 첫 태그에 애니메이션 속성을 붙인다(변형 기준점 = 그 요소)
    return html[:i] + f' data-s="{s}" data-a="{a}"{oo}' + html[i:]
def tag(k): return {'off': '<span class="tag t-off">공식</span>', 'rep': '<span class="tag t-rep">보도</span>', 'est': '<span class="tag t-est">추정</span>'}[k]
def card(top, flag, lab, t, num, suf, col, small=''):
    return (f'<div class="pc" style="top:{top}px"><div class="lb"><span class="flag">{flag}</span>{lab}{tag(t)}</div>'
            f'<div class="v" style="color:var(--{col})"><span data-count="{num}" data-dec="{1 if num % 1 else 0}">0</span><small>{suf}</small></div>{small}</div>')
SP = []
def add(id, audio, body, cues): open(f's/{id}.html', 'w').write(page(body)); SP.append(dict(id=id, audio=audio, cues=cues))
# 0 훅: 미국 vs 한국
add('0', 0, A(0, card(500, '🇺🇸', '미국 정가', 'rep', 147, '만원', 'r')) +
    A(1, card(860, '🇰🇷', '한국 약국 평균', 'rep', 30, '만원', 'y')), [0, '한국'])
# 1 일본 반전
add('1', 1, A(0, card(520, '🇯🇵', '일본 보험 약가', 'off', 4.8, '만원', 'g'), 'zoom') +
    A(0, '<div style="position:absolute;right:90px;top:430px"><div style="font-family:BH;font-size:180px;color:var(--y);transform:rotate(12deg);paint-order:stroke fill;-webkit-text-stroke:12px #000">?!</div></div>', 'pop'), [0])
# 2 단서
add('2', 2, A(0, '<div style="position:absolute;left:80px;top:500px"><div class="stamp" style="position:relative">단!</div></div>', 'pop') +
    A(0, '<div class="pc" style="top:720px;border-color:var(--g)"><div class="lb"><span class="flag">🇯🇵</span>당뇨 · 보험 처방일 때만</div></div>', 'left') +
    A(1, '<div class="pc" style="top:950px;border-color:var(--r)"><div class="lb">비만 목적 자유진료 '+tag('est')+'</div>'
         '<div class="v" style="color:var(--r);font-size:120px">훨씬 비싸요 ↑</div></div>', 'left'), [0, '살을'])
# 3 왜?
add('3', 3, A(0, '<div class="big" style="top:520px">같은 회사<br>같은 성분</div>', 'fade') +
    A(1, '<div class="big" style="top:820px;color:var(--sub)"><s>원가 차이</s> ✕</div>', 'pop') +
    A(2, '<div class="big" style="top:980px;color:var(--y)">누가 정하느냐!</div>', 'zoom'), [0, '원가가', '누가'])
# 4 세 나라
add('4', 4, A(0, '<div class="row3" style="top:500px"><span class="flag">🇯🇵</span><span class="t">정부가<br><span class="g">약가를 정함</span></span></div>', 'left') +
    A(1, '<div class="row3" style="top:735px"><span class="flag">🇺🇸</span><span class="t">정가 뒤에<br><span class="r">숨은 할인</span></span></div>', 'left') +
    A(2, '<div class="row3" style="top:970px;border-color:var(--y)"><span class="flag">🇰🇷</span><span class="t">비급여 →<br><span class="y">공급가가 가격의 바닥</span></span></div>', 'left'), [0, '미국은', '한국은'])
# 5 질문 + 본편
add('5', 5, A(0, '<div class="big" style="top:540px">🇰🇷 한국 가격<br><span class="y">내려갈까?</span></div>', 'zoom') +
    A(1, '<div style="position:absolute;left:0;right:0;top:960px;text-align:center"><span class="pill" style="background:var(--r);color:#fff;font-size:64px;padding:20px 60px">▶ 본편에서 확인</span></div>', 'pop'), [0, '숫자로'])
json.dump(SP, open('spec.json', 'w'), ensure_ascii=False, indent=0); print(len(SP))
