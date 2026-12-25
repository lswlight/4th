"""10탄 모션그래픽 13개 → build/gfx/Gxx.mp4 (+ 마지막 단계 화면 Gxx_last.png, 조립-6 검수용)
cuts_v5.md '그래픽' 설명과 단계표 그대로. 세어 오르는 동안 숫자는 띄우지 않는다(조립-15).
    python3 gfx.py [G01 …]"""
import json, math, sys, os
from gfxlib import *
D = os.path.dirname(os.path.abspath(__file__)); OUT = f'{D}/gfx'
TL = json.load(open(f'{D}/timeline.json'))
XF = 0.4
LN = {c['no']: c for c in TL['lines']}
SCR = {s['img']: s for s in TL['screens'] if s['kind'] == '그래픽'}
PINK = (236, 150, 170)


def at(no, sub=None):
    c = LN[no]
    if sub is None: return c['t0'] + (c['words'][0][0] if c['words'] else 0)
    k = c['text'].find(sub); assert k >= 0, (no, sub); return c['ct'][k]


def end(no): c = LN[no]; return c['t0'] + c['dur']


STEPS = {'G01': [(20,), (21,), (22,), ('end', 22)], 'G02': [(88,), (89,)], 'G03': [(94,)], 'G26': [(99,), (99, '3,404원')],
         'G04': [(118,), (119,)], 'G05': [(136,), (137,), (138,)], 'G06': [(188,), (189,)],
         'G07': [(213,), (215,), (216,)], 'G08': [(217,), (220,), (221,)], 'G10': [(265,), (265, '1조')],
         'G27': [(270,), (273,), (274,), (275,)], 'G11': [(277,), (278,)], 'G12': [(285,), (286,), (286, '비만 치료')]}


def note(d, txt, a, y=820):
    if a > 0: ctext(d, W / 2, y, txt, F(500, 34), alpha(SUB, a))


def won(v):  # 원 단위 → '4만 1,934원'
    m, r = divmod(int(v), 10000)
    return (f'{m}만 ' if m else '') + (f'{r:,}원' if r else '원').strip() if r else f'{m}만 원'


def hbar(d, x0, y, w, h, col, a, r=10):
    if w > 2: d.rounded_rectangle((x0, y, x0 + w, y + h), r, fill=alpha(col, a))


# ---------------- G01 두 갈래 → 1년 패널 ----------------
def g01(d, im, t, S):
    up = prog(t, S[3], 0.7)            # 단계 ④: 도식이 위로 밀려나며 흐려짐
    dy = -120 * up; fa = 1 - up
    a0 = prog(t, S[0], 0.5) * fa
    ctext(d, W / 2, TOP + 30 + dy * 0.4, '지훈 씨가 버는 돈', F(900, 60), alpha(WHITE, a0 / max(fa, 1e-3) * (1 - up)))
    # 줄기와 두 갈래
    cx, y0 = W / 2, 330 + dy
    d.line([(cx, y0), (cx, y0 + 50)], fill=alpha(GREY, a0), width=4)
    d.line([(cx - 420, y0 + 50), (cx + 420, y0 + 50)], fill=alpha(GREY, a0), width=4)
    for k, (head, body, sub, col, s) in enumerate([('처방약', '조제료', '건강보험이 정함', BLUE, S[1]),
                                                   ('일반의약품', '사 온 가격 + 이익', '약국이 붙임', GREEN, S[2])]):
        x = cx + (-420 if k == 0 else 420); a = prog(t, s, 0.5) * fa
        d.line([(x, y0 + 50), (x, y0 + 100)], fill=alpha(GREY, a0), width=4)
        box(d, (x - 330, y0 + 100, x + 330, y0 + 400), fill=(255, 255, 255, int(16 * a)), outline=alpha(col, a * 0.85), w=3)
        ctext(d, x, y0 + 160, head, F(700, 44), alpha(SUB, a))
        ctext(d, x, y0 + 260, body, F(900, 64), alpha(col, a))
        ctext(d, x, y0 + 345, sub, F(500, 36), alpha(SUB, a))
    if up > 0:  # 1년 패널
        b = prog(t, S[3] + 0.3, 0.6)
        x0, x1, yy = 420, W - 420, 250
        box(d, (x0, yy, x1, yy + 560), fill=(14, 20, 34, int(235 * b)), outline=alpha(GOLD, b * 0.6), w=2)
        ctext(d, W / 2, yy + 55, '박지훈 약국 1년', F(900, 52), alpha(GOLD, b))
        rows = [('처방', '하루 약 70건'), ('조제료', '연 1억 2,600만 원'), ('일반의약품 이익', '연 3,600만 원'),
                ('임대료·오후 직원·운영비', '연 − 7,400만 원')]
        for k, (l, v) in enumerate(rows):
            y = yy + 140 + k * 72; c = prog(t, S[3] + 0.5 + k * 0.35, 0.4) * b
            ctext(d, x0 + 50, y, l, F(700, 40), alpha(SUB, c), 'lm'); ctext(d, x1 - 50, y, v, F(900, 44), alpha(WHITE, c), 'rm')
        c = prog(t, S[3] + 2.0, 0.5) * b; y = yy + 140 + 4 * 72 + 20
        d.line([(x0 + 40, y - 40), (x1 - 40, y - 40)], fill=alpha(GOLD, c * 0.6), width=2)
        ctext(d, x0 + 50, y + 4, '잔액', F(900, 46), alpha(WHITE, c), 'lm')
        ctext(d, x1 - 50, y + 4, '연 8,800만 원 · 월 약 733만 원', F(900, 46), alpha(GOLD, c), 'rm')
        note(d, '세전 금액, 종합소득세 별도 · 각 항목 반올림', prog(t, S[3] + 2.4, 0.4), 835)


# ---------------- G02 조제료 없음 ----------------
def g02(d, im, t, S):
    title(d, '처방약인데, 조제료가 없다', t)
    rows = [('보통 처방약', [('약 가격', BLUE, 0.62), ('조제료', GREEN, 0.38)]),
            ('마운자로', [('사 온 가격', BLUE, 0.62), ('조제료', GREEN, 0.38)])]
    x0, wid = MX + 330, W - 2 * MX - 330
    for k, (lab, segs) in enumerate(rows):
        y = 380 + k * 210; a = prog(t, 0.2 + 0.4 * k, 0.5)
        ctext(d, MX, y + 55, lab, F(900, 46), alpha(WHITE, a), 'lm')
        x = x0
        for j, (nm, col, fr) in enumerate(segs):
            w = wid * fr
            if k == 1 and j == 1:  # 조제료 없음
                n = prog(t, S[0], 0.5)
                d.rounded_rectangle((x + 6, y, x + w, y + 110), 12, outline=alpha(GREY, a), width=3,
                                    fill=alpha(GREEN, a * (1 - n) * 0.9))
                ctext(d, x + w / 2, y + 55, '없음' if n > 0.5 else nm, F(900, 44), alpha(RED if n > 0.5 else (20, 24, 34), a))
            else:
                d.rounded_rectangle((x + 6, y, x + w, y + 110), 12, fill=alpha(col, a * 0.9))
                ctext(d, x + w / 2, y + 55, nm, F(900, 44), alpha((20, 24, 34), a))
            x += w
    b = prog(t, S[1], 0.5)
    y = 380 + 210 + 110 + 30
    d.rounded_rectangle((x0 + wid * 0.48, y, x0 + wid * 0.62, y + 6), 3, fill=alpha(GOLD, b))
    ctext(d, x0 + wid * 0.55, y + 60, '판 가격 − 사 온 가격 = 지훈 씨 몫', F(900, 48), alpha(GOLD, b))


# ---------------- G03 한 상자에 남는 돈 ----------------
def g03(d, im, t, S):
    title(d, '2.5mg 한 상자에 남는 돈', t)
    x0 = MX + 260; full = W - 2 * MX - 260 - 320; mx = 41934
    for k, (lab, v, col) in enumerate([('9월', 41934, GOLD), ('12월', 17934, RED)]):
        y = 400 + k * 190; g = prog(t, 0.3 + k * 0.6, 0.9)
        ctext(d, MX + 60, y + 55, lab, F(900, 50), alpha(WHITE, 1), 'lm')
        hbar(d, x0, y, full * v / mx * g, 110, col, 0.95)
        if g >= 1: ctext(d, x0 + full * v / mx + 30, y + 55, won(v), F(900, 52), col, 'lm')
    c = prog(t, 1.9, 0.5)
    ctext(d, W / 2, 800, '넉 달 만에 절반 아래로', F(900, 54), alpha(GOLD, c))


# ---------------- G26 29만 6천 원 쪼개기 ----------------
def g26(d, im, t, S):
    title(d, '29만 6천 원을 받으면', t)
    x0, wid, y, h = MX, W - 2 * MX, 420, 120; tot = 296000
    a = prog(t, 0.2, 0.6)
    w1 = wid * 278066 / tot
    hbar(d, x0, y, wid, h, GREY, a * 0.5)
    hbar(d, x0, y, w1 * prog(t, 0.6, 1.0), h, BLUE, a)
    if t > 1.6:
        ctext(d, x0 + w1 / 2, y + h / 2, '27만 8,066원', F(900, 50), (20, 24, 34))
        ctext(d, x0 + w1 / 2, y + h + 60, '약을 만들고 실어 온 쪽', F(700, 40), SUB)
    b = prog(t, 1.8, 0.5)
    xg = x0 + w1
    d.rounded_rectangle((xg, y, x0 + wid, y + h), 10, fill=alpha(GOLD, b))
    # 차이 확대 상자
    e = prog(t, S[1] - 0.3, 0.6)
    bx0, bx1, by = 1060, W - MX, 640
    if b > 0:
        d.line([(xg, y + h), (bx0, by)], fill=alpha(GOLD, b * 0.6), width=2); d.line([(x0 + wid, y + h), (bx1, by)], fill=alpha(GOLD, b * 0.6), width=2)
        box(d, (bx0, by, bx1, by + 150), fill=(242, 196, 90, int(30 * b)), outline=alpha(GOLD, b), w=2)
        ctext(d, bx0 + 40, by + 45, '차이 1만 7,934원', F(900, 44), alpha(GOLD, b), 'lm')
        cw = (bx1 - bx0 - 80) * 3404 / 17934 * e
        hbar(d, bx1 - 40 - cw, by + 85, cw, 44, RED, e, 6)
        if e >= 1: ctext(d, bx1 - 50 - cw, by + 107, '카드사 3,404원', F(900, 38), RED, 'rm')


# ---------------- G04 결제 시차 ----------------
def g04(d, im, t, S):
    title(d, '연말, 돈이 나가는 날과 들어오는 날', t)
    y = 560; x0, x1 = MX, W - MX
    d.line([(x0, y), (x1, y)], fill=alpha(GREY, 1), width=4)
    marks = [(x0 + 120, '12월 마지막 주'), (x0 + 520, '12월 31일'), (x1 - 520, '새해 연휴'), (x1 - 120, '연휴 뒤')]
    for x, lab in marks:
        d.line([(x, y - 14), (x, y + 14)], fill=alpha(GREY, 1), width=4); ctext(d, x, y + 50, lab, F(700, 36), SUB)
    a = prog(t, S[0], 0.5)
    xb = x0 + 520
    hbar(d, xb - 170, y - 190, 340, 80, GREY, a * 0.8); ctext(d, xb, y - 150, '평소 도매 결제', F(900, 38), alpha((20, 24, 34), a))
    g = prog(t, S[0] + 0.4, 0.6)
    hbar(d, xb - 170, y - 190 - 90 * g, 340, 86 * g, RED, a)
    if g >= 1: ctext(d, xb, y - 237, '+ 마운자로 726만 원', F(900, 38), (20, 24, 34))
    ctext(d, xb, y - 75, '↓ 나감', F(900, 40), alpha(RED, a))
    b = prog(t, S[1], 0.5); p = prog(t, S[1] + 0.3, 1.6)
    xs, xe = x0 + 120, x1 - 120
    d.line([(xs, y + 120), (xs + (xe - xs) * p, y + 120)], fill=alpha(GREEN, b), width=6)
    if p >= 1: d.polygon([(xe, y + 120), (xe - 26, y + 104), (xe - 26, y + 136)], fill=GREEN)
    ctext(d, xs, y + 165, '손님 카드 결제', F(700, 38), alpha(GREEN, b), 'lm')
    ctext(d, xe, y + 165, '통장 입금', F(700, 38), alpha(GREEN, prog(t, S[1] + 1.9, 0.4)), 'rm')
    c = prog(t, S[1] + 2.2, 0.5)
    box(d, (xb + 60, y + 205, x1 - 520 - 60 + 200, y + 285), fill=(235, 110, 95, int(40 * c)), outline=alpha(RED, c), w=2)
    ctext(d, (xb + 60 + x1 - 520 + 140) / 2, y + 245, '그 사이 며칠, 돈이 비는 칸', F(900, 40), alpha(RED, c))


# ---------------- G05 큰 약국 ↔ 지훈 씨 약국 ----------------
def g05(d, im, t, S):
    title(d, '같은 약, 다른 조건', t)
    cols = [('큰 약국', '한 번에 수십 상자 주문', GOLD), ('지훈 씨 약국', '한 주에 몇 상자', BLUE)]
    for k, (h, b, col) in enumerate(cols):
        x0 = MX + k * 830; a = prog(t, S[0] + 0.5 * k, 0.5)
        box(d, (x0, 300, x0 + 790, 560), fill=(255, 255, 255, int(18 * a)), outline=alpha(col, a * 0.85), w=3)
        ctext(d, x0 + 395, 370, h, F(900, 52), alpha(col, a)); ctext(d, x0 + 395, 470, b, F(700, 42), alpha(WHITE, a))
    c = prog(t, S[1], 0.5)
    for j, s in enumerate(['도매 결제 조건이 달라짐', '카드 결제 할인·적립']):
        cc = prog(t, S[1] + 0.6 * j, 0.5)
        ctext(d, MX + 395, 610 + j * 56, '＋ ' + s, F(700, 40), alpha(GOLD, cc))
    ctext(d, MX + 830 + 395, 638, '해당 없음', F(700, 40), alpha(GREY, c))
    e = prog(t, S[2], 0.5)
    box(d, (MX, 740, W - MX, 840), fill=(242, 196, 90, int(36 * e)), outline=alpha(GOLD, e * 0.8), w=2)
    ctext(d, W / 2, 790, '한 상자 2만 원 안쪽에서 그 몇 퍼센트 = 가격을 더 내릴 여유', F(900, 44), alpha(GOLD, e))


# ---------------- G06 실온 누적 21일 ----------------
def g06(d, im, t, S):
    title(d, '냉장고 밖, 모두 합쳐 21일', t, sub='실온 30℃ 이하')
    a = prog(t, S[0], 0.5); n = 21; x0 = MX + 40; cw = (W - 2 * MX - 80) / n; y = 430
    for k in range(n):
        d.rounded_rectangle((x0 + k * cw + 4, y, x0 + (k + 1) * cw - 4, y + 120), 8, outline=alpha(GREY, a), width=2)
    # 꺼냄 5일 → 넣음(멈춤) → 꺼냄 4일 이어서
    f1 = 5 * prog(t, S[0] + 0.8, 1.6)
    f2 = 4 * prog(t, S[1] + 1.2, 1.4)
    for k in range(int(f1 + f2)):
        col = ORANGE if k < 5 else RED
        d.rounded_rectangle((x0 + k * cw + 4, y, x0 + (k + 1) * cw - 4, y + 120), 8, fill=alpha(col, 0.95))
    ctext(d, x0 + 2.5 * cw, y + 175, '꺼낸 날', F(700, 38), alpha(ORANGE, prog(t, S[0] + 1.6, 0.4)))
    b = prog(t, S[1], 0.4)
    ctext(d, x0 + 5 * cw, y - 50, '다시 넣음', F(700, 38), alpha(BLUE, b))
    if b > 0: d.line([(x0 + 5 * cw, y - 20), (x0 + 5 * cw, y + 140)], fill=alpha(BLUE, b), width=4)
    ctext(d, x0 + 7 * cw, y + 175, '또 꺼내면 이어서', F(700, 38), alpha(RED, prog(t, S[1] + 1.4, 0.4)))
    ctext(d, x0 + n * cw, y + 175, '21일', F(900, 42), alpha(WHITE, a), 'rm')
    ctext(d, W / 2, 760, '처음으로 돌아가지 않는다', F(900, 54), alpha(GOLD, prog(t, S[1] + 2.6, 0.5)))
    note(d, '보관 기준 — 2~8℃ 냉장·차광 · 실온 30℃ 이하 누적 21일 · 얼면 폐기', prog(t, S[1] + 3.0, 0.4), 835)


# ---------------- G07 매출·매입·차이 ----------------
def g07(d, im, t, S):
    title(d, '마운자로 1년', t)
    x0 = MX + 240; full = W - 2 * MX - 240 - 330; mx = 10519
    rows = [('매출', 10519, GOLD, S[0]), ('매입', 9926, BLUE, S[1])]
    for k, (lab, v, col, s) in enumerate(rows):
        y = 360 + k * 160; g = prog(t, s + 0.2, 0.9)
        ctext(d, MX + 20, y + 50, lab, F(900, 48), alpha(WHITE, prog(t, s, 0.4)), 'lm')
        hbar(d, x0, y, full * v / mx * g, 100, col, 0.95)
        if g >= 1: ctext(d, x0 + full * v / mx + 26, y + 50, man(v) + ' 원', F(900, 46), col, 'lm')
    c = prog(t, S[1] + 1.3, 0.5)
    xg = x0 + full * 9926 / mx
    if c > 0:
        d.rounded_rectangle((xg, 360, x0 + full, 460), 6, outline=alpha(RED, c), width=4)
        ctext(d, MX + 20, 700, '차이', F(900, 48), alpha(WHITE, c), 'lm')
        ctext(d, x0, 700, '593만 원', F(900, 72), alpha(RED, c), 'lm')
    e = prog(t, S[2], 0.5)
    ctext(d, x0 + 420, 700, '= 매출의 5.6%', F(900, 56), alpha(GOLD, e), 'lm')


# ---------------- G08 1년 비용 → 잔액 ----------------
COST = [('카드 수수료', '− 121만'), ('냉장고 감가', '− 36만'), ('전기·기록계·보냉팩', '− 48만'), ('직원 근무 연장', '− 300만'),
        ('일반의약품·상담 이익 감소', '− 72만'), ('새 손님 다른 구매 이익', '+ 36만'), ('폐기', '0원')]


def g08(d, im, t, S):
    title(d, '차이 593만 원에서 비용을 빼면', t)
    sh = prog(t, S[1], 0.7)
    x0 = MX + 0; x1 = 1000 - 260 * sh; fs = 38
    for k, (l, v) in enumerate(COST):
        y = 330 + k * 64; a = prog(t, S[0] + 0.35 * k, 0.4)
        ctext(d, x0, y, l, F(700, fs), alpha(SUB, a), 'lm')
        ctext(d, x1, y, v, F(900, fs + 2), alpha(GREEN if v.startswith('+') else WHITE, a), 'rm')
    note(d, '2025년 9월 ~ 2026년 8월 12개월 · 매출 전액 신용카드 1.15% 결제로 계산', prog(t, S[0] + 2.6, 0.4) * (1 - prog(t, S[1], 0.4)), 820)
    b = prog(t, S[1] + 0.3, 0.5)
    if b > 0:
        bx = 900; by0, by1 = 760, 330
        d.line([(bx, by0), (W - MX, by0)], fill=alpha(GREY, b), width=2)
        hh = (by0 - 420) * 52 / 593 * prog(t, S[1] + 0.5, 0.8)
        ref = (by0 - 420)
        hbar(d, 1050, by0 - ref, 200, ref, GREY, b * 0.85)   # 빈 상자 금지(조립 규칙): 차이 593만 막대를 채움
        ctext(d, 1150, by0 - ref - 40, '593만 원', F(900, 40), alpha(WHITE, b))
        ctext(d, 1150, by0 + 40, '차이 593만', F(700, 36), alpha(SUB, b))
        hbar(d, 1450, by0 - hh, 200, hh, GOLD, b)
        ctext(d, 1550, by0 + 40, '잔액', F(700, 36), alpha(SUB, b))
        if prog(t, S[1] + 0.5, 0.8) >= 1: ctext(d, 1550, by0 - hh - 60, '연 52만 원', F(900, 54), GOLD)
    c = prog(t, S[2], 0.5)
    ctext(d, 1550, 380, '월 약 4만 3천 원', F(900, 50), alpha(WHITE, c))
    note(d, '세전 예시 금액 · 처방전 조제는 부가세 면세 · 종합소득세 별도 · 각 항목 반올림', prog(t, S[2] + 0.4, 0.4), 856)


# ---------------- G10 분기 유통액 ----------------
def g10(d, im, t, S):
    title(d, '마운자로 국내 유통액', t, sub='2026년')
    q = [('1분기', 3232), ('2분기', 4212), ('3분기', 5170)]; base = 760; mx = 5170; hmax = 360
    for k, (lab, v) in enumerate(q):
        x = 520 + k * 300; g = prog(t, S[0] + 0.3 + 0.7 * k, 1.0)
        hbar(d, x - 90, base - hmax * v / mx * g, 180, hmax * v / mx * g, BLUE, 0.95)
        ctext(d, x, base + 40, lab, F(700, 38), SUB)
        if g >= 1: ctext(d, x, base - hmax * v / mx - 40, f'{v:,}억', F(900, 44), WHITE)
    c = prog(t, S[1], 0.5)
    box(d, (1360, 420, W - MX, 640), fill=(242, 196, 90, int(30 * c)), outline=alpha(GOLD, c), w=2)
    ctext(d, (1360 + W - MX) / 2, 480, '합계', F(700, 40), alpha(SUB, c))
    ctext(d, (1360 + W - MX) / 2, 570, '1조 2,613억 원', F(900, 56), alpha(GOLD, c))
    note(d, '분기별 금액 반올림으로 합계와 1억 원 차이', prog(t, S[1] + 0.5, 0.4), 835)


# ---------------- G27 1억 519만 원은 어디로 ----------------
G27 = [('제약사·도매상 (매입 대금)', 9926, BLUE), ('직원 근무 연장', 300, PINK), ('카드사 수수료', 121, ORANGE),
       ('지훈 씨 잔액', 52, GOLD), ('전기·기록계·보냉팩', 48, GREY), ('냉장고 (180만 원 ÷ 5년)', 36, GREY)]


def g27(d, im, t, S):
    title(d, '1억 519만 원은 어디로', t)
    x0 = 760; full = W - MX - x0 - 230; sc = full / 300   # 300만 = 막대 끝, 9,926만은 끊어 그림
    hi = 0 if t >= S[1] else None
    if t >= S[2]: hi = (1, 2)
    if t >= S[3]: hi = (3,)
    for k, (l, v, col) in enumerate(G27):
        y = 290 + k * 80; a = prog(t, S[0] + 0.3 * k, 0.5)
        on = hi is None or (k == hi if isinstance(hi, int) else k in hi)
        dim = 1.0 if on else 0.35
        ctext(d, MX - 10, y + 32, l, F(900 if on and hi is not None else 700, 38), alpha(WHITE if on else SUB, a * (0.6 + 0.4 * dim)), 'lm')
        g = prog(t, S[0] + 0.3 * k + 0.2, 0.8)
        w = (full + 60 if v > 300 else v * sc) * g
        hbar(d, x0, y, w, 64, col, a * dim)
        if v > 300 and g > 0.6:   # 끊긴 막대 표시
            xb = x0 + full - 40
            d.polygon([(xb, y - 6), (xb + 18, y - 6), (xb + 8, y + 70), (xb - 10, y + 70)], fill=BG1)
        if g >= 1: ctext(d, x0 + w + 24, y + 32, man(v) + ' 원', F(900, 40), alpha(col if col != GREY else WHITE, a * dim), 'lm')
    note(d, '매입 대금·비용·냉장고 감가 배분을 포함한 정산이라 각 쪽의 이익이 아닙니다', prog(t, S[0] + 2.5, 0.4), 800)
    note(d, '일반의약품·상담 이익 감소 72만 원과 새 손님의 다른 구매 이익 36만 원은 잔액 계산에만 포함', prog(t, S[0] + 2.5, 0.4), 842)


# ---------------- G11 약국 전체 ----------------
def g11(d, im, t, S):
    title(d, '지훈 씨 약국 전체', t)
    x0 = MX + 300; full = W - 2 * MX - 300 - 360
    a = prog(t, S[0], 0.5)
    ctext(d, MX, 300, '1년 매출', F(900, 46), alpha(WHITE, a), 'lm')
    for k, (lab, v, col) in enumerate([('전', 66000, GREY), ('후', 76519, GOLD)]):
        y = 350 + k * 95; g = prog(t, S[0] + 0.4 + 0.6 * k, 0.9)
        ctext(d, MX + 40, y + 38, lab, F(700, 38), alpha(SUB, a), 'lm')
        hbar(d, x0, y, full * v / 76519 * g, 76, col, a)
        if g >= 1: ctext(d, x0 + full * v / 76519 + 24, y + 38, ('6억 6천만 원' if k == 0 else '7억 6,519만 원'), F(900, 42), col, 'lm')
    b = prog(t, S[1], 0.5)
    ctext(d, MX, 580, '지훈 씨 월 수입', F(900, 46), alpha(WHITE, b), 'lm')
    for k, (lab, v, col) in enumerate([('전', 733, GREY), ('후', 738, GOLD)]):
        y = 630 + k * 85; g = prog(t, S[1] + 0.4 + 0.6 * k, 0.9)
        ctext(d, MX + 40, y + 34, lab, F(700, 38), alpha(SUB, b), 'lm')
        ww = full * 0.55 * v / 738
        hbar(d, x0, y, ww * g, 68, col, b)
        if g >= 1: ctext(d, x0 + ww + 24, y + 34, f'약 {v}만 원', F(900, 42), col, 'lm')
    ctext(d, W - MX, 672, '거의 그대로', F(900, 50), alpha(RED, prog(t, S[1] + 2.0, 0.5)), 'rm')
    if t > S[1] + 2.4: note(d, '세전, 종합소득세 별도', prog(t, S[1] + 2.4, 0.4), 830)


# ---------------- G12 급여 재신청 갈래 ----------------
def g12(d, im, t, S):
    title(d, '2026년 6월, 건강보험 재신청', t, sub='당뇨 치료에 쓰는 경우 한정')
    a = prog(t, S[0] + 0.3, 0.5); cx = W / 2
    box(d, (cx - 360, 330, cx + 360, 430), fill=(255, 255, 255, int(20 * a)), outline=alpha(WHITE, a * 0.6))
    ctext(d, cx, 380, '받아들여지면', F(900, 46), alpha(WHITE, a))
    for k, (h, l1, l2, col, s) in enumerate([('당뇨 치료 처방', '조제료가 붙음', '가격도 정해짐', GREEN, S[1]),
                                             ('비만 치료 처방', '지금처럼 비급여', '약국마다 가격을 정함', ORANGE, S[2])]):
        b = prog(t, s, 0.5); x = cx + (-430 if k == 0 else 430)
        d.line([(cx, 430), (x, 500)], fill=alpha(GREY, b), width=4)
        box(d, (x - 380, 500, x + 380, 790), fill=(255, 255, 255, int(16 * b)), outline=alpha(col, b * 0.9), w=3)
        ctext(d, x, 565, h, F(900, 50), alpha(col, b)); ctext(d, x, 660, l1, F(700, 42), alpha(WHITE, b))
        ctext(d, x, 730, l2, F(700, 42), alpha(WHITE, b))


FN = {'G01': g01, 'G02': g02, 'G03': g03, 'G26': g26, 'G04': g04, 'G05': g05, 'G06': g06, 'G07': g07, 'G08': g08,
      'G10': g10, 'G27': g27, 'G11': g11, 'G12': g12}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    last = '--last' in sys.argv; args = [a for a in sys.argv[1:] if a != '--last']
    for g in args or FN:
        s = SCR[g]; dur = s['end'] - s['start'] + XF
        S = [(end(x[1]) + 0.15 if x[0] == 'end' else at(*x)) - s['start'] for x in STEPS[g]]
        fn = FN[g]
        if not last: render(g, dur, lambda d, im, t: fn(d, im, t, S), OUT)
        im, d = canvas(); fn(d, im, dur - 0.05, S); im.save(f'{OUT}/{g}_last.png')
        print(g, round(dur, 1), [round(x, 2) for x in S], flush=True)
