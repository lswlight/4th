# 휴대폰 장면 합성: 장 모션(mg/NN.mp4) 위에 휴대폰 화면(직접 녹화 또는 캡처)과
# 형광펜·확대 카드를 나레이션 시각에 맞춰 얹는다 → vid/NN.mp4
# 사용: python3 compose.py [장번호 ...]   (없으면 전부)
import json, subprocess, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

FPS = 30; W, H = 1920, 1080
SX, SY, SW, SH = 1332, 136, 440, 866          # 휴대폰 화면 위치(장표 기준)
NOTCH = (1552 - 60, 142, 1552 + 60, 174)      # 휴대폰 노치
MAG_C, MAG_BOX = (486, 826), (800, 290)       # 확대 카드 중심과 최대 크기(사진 자리 위)
REC = 'rec/screen.mp4'; CROP = (0, 90, 1080, 2125)  # 녹화: 상태줄·하단 버튼 잘라냄

# 장면 설정: src = ('rec', 시작초, 멈출초, 멈춤 프레임) 또는 ('img', 파일)
# ev = (키워드, 확대 영역 또는 None, [형광펜 사각형...])  좌표는 원본 화면 픽셀
S = {
 '01': dict(src=('img', 'hold/t4.0.png'), ev=[]),
 '03': dict(src=('rec', 24.0, 28.5, 'hold/t28.5.png'), ev=[('29일과', None, [(40, 1605, 350, 1730)])]),
 '04': dict(src=('rec', 0.0, 0.5, 'hold/t0.5.png'), ev=[
     ('쇼핑몰배송지를', (20, 990, 1060, 1450), [(50, 1060, 260, 1290)]),
     ('여권을확인', (20, 990, 1060, 1450), [(790, 1060, 990, 1400)])]),
 '05': dict(src=('img', 'src/mobile/m_faq_med.png'), ev=[
     ('일본의료기관', (20, 880, 1150, 1380), [(40, 995, 1010, 1135)])]),
 '06': dict(src=('rec', 1.5, 4.0, 'hold/t4.0.png'), ev=[
     ('픽업장소가아니라고', (30, 395, 1060, 590), [(44, 406, 1042, 581)]),
     ('주소와전화번호를', (30, 800, 1060, 1530), [(40, 1140, 1050, 1240)]),
     ('이주소에서는', (60, 1580, 1020, 1860), [(240, 1620, 940, 1690)])]),
 '07': dict(src=('rec', 8.0, 10.5, 'hold/t10.5.png'), ev=[
     ('국제여객', (60, 1390, 1020, 1760), [(210, 1545, 880, 1605)]),
     ('수령시간은', (60, 1390, 1020, 1760), [(210, 1625, 780, 1685)])]),
 '09': dict(src=('rec', 29.5, 31.5, 'hold/t31.5.png'), ev=[
     ('실제로', (40, 560, 1050, 980), [(73, 656, 350, 789), (379, 816, 653, 945), (680, 816, 960, 945)]),
     ('점심과', (40, 560, 1050, 980), [(379, 656, 960, 789), (73, 816, 350, 945)]),
     ('도착하는날', (50, 970, 1060, 1290), [(60, 1025, 1050, 1125)])]),
 '10': dict(src=('rec', 35.0, 37.5, 'hold/t37.5.png'), ev=[
     ('찾아가실수', (60, 1060, 1050, 1360), [(130, 1225, 1000, 1345)]),
     ('여권이름과', (60, 1480, 1050, 1770), [(130, 1495, 1000, 1555)])]),
 '11': dict(src=('img', 'src/mobile/m_faq_hosp.png'), ev=[
     ('공식자주', (20, 810, 1150, 990), [(40, 830, 1130, 975)]),
     ('보내기어렵다고', (20, 1020, 1150, 1400), [(40, 1100, 1130, 1330)])]),
}

words = json.load(open('words.json'))
ease = lambda p: 1 - (1 - min(1, max(0, p))) ** 3

def kw_time(n, kw):
    ws = words[int(n) - 1]['words']; acc = ''; idx = []
    for w in ws:
        acc += w['w'].replace(' ', '').replace(',', '').replace('.', ''); idx.append((len(acc), w['s']))
    p = acc.find(kw)
    if p < 0: print('  키워드 못 찾음', n, kw); return None
    for L, t in idx:
        if L > p: return t

def fit(im):
    """원본 화면 이미지를 휴대폰 화면(440x866)에 꽉 채우는 배율과 x 오프셋"""
    s = max(SW / im.width, SH / im.height); return s, (SW - im.width * s) / 2, (SH - im.height * s) / 2

def hl_layer(size, rects, s, ox, oy, a, width=4):
    lay = Image.new('RGBA', size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x0, y0, x1, y1 in rects:
        r = [x0 * s + ox, y0 * s + oy, x1 * s + ox, y1 * s + oy]
        d.rounded_rectangle(r, radius=max(4, int(10 * s * 2)), fill=(255, 214, 0, int(80 * a)), outline=(228, 87, 46, int(255 * a)), width=width)
    return lay

mask = Image.new('L', (SW, SH), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, SW - 1, SH - 1], radius=46, fill=255)

def rec_frames(t0, t1):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(t1 - t0 + 0.05), '-i', REC, '-vf',
        f'fps={FPS},crop={CROP[2]}:{CROP[3]}:{CROP[0]}:{CROP[1]},scale={SW}:{SH}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    n = len(raw) // (SW * SH * 3)
    return [Image.frombytes('RGB', (SW, SH), raw[i * SW * SH * 3:(i + 1) * SW * SH * 3]) for i in range(n)]

def card(src_full, rect, hls):
    x0, y0, x1, y1 = rect; c = src_full.crop(rect)
    k = min(MAG_BOX[0] / c.width, MAG_BOX[1] / c.height); c = c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS).convert('RGBA')
    c = Image.alpha_composite(c, hl_layer(c.size, [(a - x0, b - y0, e - x0, f - y0) for a, b, e, f in hls], k, 0, 0, 1, width=5))
    B = 10; out = Image.new('RGBA', (c.width + 2 * B + 40, c.height + 2 * B + 40), (0, 0, 0, 0))
    sh = Image.new('RGBA', out.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([24, 28, 24 + c.width + 2 * B, 28 + c.height + 2 * B], 22, fill=(60, 40, 10, 110))
    out = Image.alpha_composite(out, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(out); d.rounded_rectangle([20, 20, 20 + c.width + 2 * B, 20 + c.height + 2 * B], 20, fill=(255, 255, 255, 255), outline=(228, 87, 46, 255), width=5)
    m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, c.width - 1, c.height - 1], 12, fill=255)
    out.paste(c, (20 + B, 20 + B), m); return out

def run(n):
    sc = S[n]; D = words[int(n) - 1]['dur']; N = int(round(D * FPS))
    if sc['src'][0] == 'rec':
        _, r0, r1, hold = sc['src']; frames = rec_frames(r0, r1); full = Image.open(hold).convert('RGB')
        s, ox, oy = fit(full); holdimg = full.resize((SW, SH), Image.LANCZOS)
    else:
        full = Image.open(sc['src'][1]).convert('RGB'); s, ox, oy = fit(full)
        holdimg = full.resize((int(full.width * s), int(full.height * s)), Image.LANCZOS).crop((-int(ox), -int(oy), -int(ox) + SW, -int(oy) + SH)); frames = []
    ev = [(kw_time(n, k), r, h) for k, r, h in sc['ev']]; ev = [e for e in ev if e[0] is not None]
    cards = [card(full, r, h) if r else None for _, r, h in ev]
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'mg/{n}.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    os.makedirs('vid', exist_ok=True)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high', f'vid/{n}.mp4'], stdin=subprocess.PIPE)
    last = None
    for i in range(N):
        t = i / FPS; buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: buf = last
        last = buf; base = Image.frombytes('RGB', (W, H), buf)
        k = int((t - 0.3) * FPS)
        scr = frames[min(max(k, 0), len(frames) - 1)] if frames else holdimg
        if frames and k >= len(frames): scr = holdimg
        scr = scr.convert('RGBA')
        cur = None
        for j, (te, r, h) in enumerate(ev):
            if t >= te - 0.1: cur = j
        if cur is not None:
            te, r, h = ev[cur]; a = ease((t - te + 0.1) / 0.35)
            scr = Image.alpha_composite(scr, hl_layer((SW, SH), h, s, ox, oy, a))
        base.paste(scr.convert('RGB'), (SX, SY), mask)
        ImageDraw.Draw(base).rounded_rectangle(NOTCH, 16, fill=(17, 17, 17))
        if cur is not None and cards[cur] is not None:
            te = ev[cur][0]; a = ease((t - te + 0.1) / 0.35); c = cards[cur]
            if a < 1:
                sc_ = 0.85 + 0.15 * a; c = c.resize((max(1, int(c.width * sc_)), max(1, int(c.height * sc_))))
                al = c.split()[3].point(lambda v: int(v * a)); c.putalpha(al)
            bd = Image.new('RGBA', (790, 330), (244, 239, 230, int(255 * a)))
            base.paste(bd, (90, 662), bd)
            base.paste(c, (MAG_C[0] - c.width // 2, MAG_C[1] - c.height // 2), c)
        enc.stdin.write(base.tobytes())
    enc.stdin.close(); enc.wait(); dec.kill()
    print(n, 'D', D, 'events', [round(e[0], 2) for e in ev])

if __name__ == '__main__':
    ns = sys.argv[1:] or list(S)
    for n in ns: run(n)
