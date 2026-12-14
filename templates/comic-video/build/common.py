"""본편 조립 공용 도구: 조각 배치, 음성-글자 맞추기, 자막 줄 나누기, 패널"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # 편 폴더(build 의 부모)
sys.path.insert(0, f'{ROOT}/tts')
from read import read
P = json.load(open(f'{ROOT}/tts/pieces.json'))
AUD = [f'{ROOT}/tts/n/{i:03d}.wav' for i in range(len(P))]
IMG = f'{ROOT}/img'
F = os.path.expanduser('~/.cache/slide-video/fonts')
W, H, FPS = 1920, 1080, 30
GOLD, WHITE, RED, GREEN = (242, 196, 90), (240, 240, 240), (235, 110, 95), (140, 210, 150)
CHS = ['오프닝', '1장', '2장', '3장', '4장', '5장', '6장', '7장', '8장', '엔딩']
LEAD, GAP, TAIL = 0.6, 0.8, 1.4


def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)


def speech(path, noise=-40, d=0.18):
    log = subprocess.run(['ffmpeg', '-i', path, '-af', f'silencedetect=noise={noise}dB:d={d}', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
    se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
    T = dur(path); segs, st = [], 0.0
    for a, b in zip(ss, se + [T]):
        if a - st > 0.05: segs.append((st, a))
        st = b
    if T - st > 0.1: segs.append((st, T))
    return segs


def ns(s):
    return len(s.replace(' ', ''))


class Piece:
    """조각 하나: disp(화면) 글자 위치 → 읽는 말 글자 수 → 시각"""
    def __init__(self, i):
        self.i, self.disp, self.rd = i, P[i]['disp'], P[i]['read']
        self.segs = speech(AUD[i]); self.d = dur(AUD[i])
        self.n = ns(self.rd); self.total = sum(b - a for a, b in self.segs)

    def _t(self, ci):
        x = self.total * ci / max(1, self.n)
        for a, b in self.segs:
            if x <= b - a: return a + x
            x -= b - a
        return self.segs[-1][1]

    def at(self, k, snap=True):  # disp 위치 k
        t = self._t(ns(read(self.disp[:k]))) if k else self.segs[0][0]
        if snap:
            near = min((a for a, _ in self.segs), key=lambda s: abs(s - t))
            if abs(near - t) < 0.6: t = near
        return t

    def find(self, sub):
        k = self.disp.find(sub); assert k >= 0, (self.i, sub)
        return self.at(k)

    def cues(self, maxlen=25):
        s = self.disp
        lock = set()
        for m in re.finditer(r'\d[\d,]*만 \d[\d,]*[천원]|\d+분의 \d|\S+ 씨|약 \S+|\d[\d,.]*\S* 원|한 \S+|두 \S+|세 \S+|네 \S+', s):
            lock |= {m.start() + q for q, ch in enumerate(m.group()) if ch == ' '}
        parts, st = [], 0
        for i, ch in enumerate(s):
            if ch in ',.?!' and (i + 1 == len(s) or s[i + 1] == ' '):
                parts.append((st, i + 1)); st = i + 1
        if s[st:].strip(): parts.append((st, len(s)))
        out = []
        GOOD = ('고', '서', '며', '면', '해', '는', '은', '에', '도', '만', '지만', '과', '와', '니', '을', '를', '데')

        def split(a, b):
            seg = s[a:b].strip()
            if len(seg) <= maxlen: out.append((a, b)); return
            sp = [i for i in range(a + 1, b - 1) if s[i] == ' ' and i not in lock and s[a:i].strip()]
            if not sp: out.append((a, b)); return
            n = len(seg)

            def score(i):
                left = s[a:i].strip(); sc = abs(len(left) - n / 2)
                if left.split()[-1].endswith(GOOD): sc -= 3
                return sc
            k = min(sp, key=score); split(a, k); split(k, b)
        for a, b in parts: split(a, b)
        res = []
        for a, b in out:
            while a < b and s[a] == ' ': a += 1
            txt = s[a:b].strip()
            if not txt: continue
            res.append([self.at(a), self.at(b, snap=False) + 0.25, txt])
        for j in range(len(res) - 1):
            res[j][1] = min(max(res[j][1], res[j][0] + 0.8), res[j + 1][0] - 0.02)
        res[-1][1] = max(res[-1][1], self.segs[-1][1] + 0.2)
        return [(a, b, t.rstrip(',.') if not t.endswith(('?', '."', '?"', '!')) else t) for a, b, t in res]


def font(name, size):
    return ImageFont.truetype(f'{F}/{name}', size)


def panel_png(path, rows, pos='right', title=None, big=False):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if pos == 'full':  # 화면 전체 큰 패널: 배경 그림은 어둡게 비치고 가운데 큰 표 (7탄)
        d.rectangle([0, 0, W, H], fill=(8, 11, 18, 200))
        fl, fv, ft = font('NotoSansKR-500.ttf', 40), font('NotoSansKR-900.ttf', 58), font('NotoSansKR-900.ttf', 54)
        rh = 92 if len(rows) <= 6 else 80; th = 110 if title else 0
        pw = int(max(1100, max(d.textlength(l, font=fl) + d.textlength(v, font=fv) for l, v, _ in rows) + 200))
        ph = th + rh * len(rows) + 40; x0, y0 = (W - pw) / 2, max(60, (H - 150 - ph) / 2)
        d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 24, fill=(14, 19, 30, 235), outline=(242, 196, 90, 140), width=3)
        if title:
            d.text((x0 + (pw - d.textlength(title, font=ft)) / 2, y0 + 26), title, font=ft, fill=GOLD)
            d.line([x0 + 50, y0 + th, x0 + pw - 50, y0 + th], fill=(242, 196, 90, 150), width=2)
        for k, (lab, val, col) in enumerate(rows):
            y = y0 + th + 20 + k * rh; vw = d.textlength(val, font=fv)
            d.text((x0 + 60, y + 14), lab, font=fl, fill=(200, 205, 215)); d.text((x0 + pw - 60 - vw, y), val, font=fv, fill=col)
            if k < len(rows) - 1:
                d.line([x0 + 50, y + rh - 8, x0 + pw - 50, y + rh - 8], fill=(255, 255, 255, 45), width=1)
        im.save(path); return path
    if big:
        lab, val, col = rows[0]
        fl, fv = font('NotoSansKR-500.ttf', 40), font('NotoSansKR-900.ttf', 130)
        pw = int(max(d.textlength(val, font=fv), d.textlength(lab, font=fl)) + 160); ph = 280
        x0 = {'left': 70, 'leftlow': 70, 'right': W - pw - 70, 'rightlow': W - pw - 70}.get(pos, (W - pw) / 2)
        y0 = 110 if pos in ('top', 'left', 'right') else 590
        d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 24, fill=(12, 16, 24, 215), outline=(255, 255, 255, 60), width=2)
        d.text((x0 + (pw - d.textlength(lab, font=fl)) / 2, y0 + 34), lab, font=fl, fill=(200, 205, 215))
        d.text((x0 + (pw - d.textlength(val, font=fv)) / 2, y0 + 82), val, font=fv, fill=col)
        im.save(path); return path
    compact = len(rows) > 3
    fl = font('NotoSansKR-500.ttf', 28 if compact else 30)
    fv = font('NotoSansKR-900.ttf', 42 if compact else 60)
    ft = font('NotoSansKR-700.ttf', 30)
    rh = 66 if compact else 128; th = 62 if title else 0
    if compact:
        pw = int(max(560, max(d.textlength(l, font=fl) + d.textlength(v, font=fv) for l, v, _ in rows) + 130))
    else:
        pw = int(max(500, max(max(d.textlength(v, font=fv), d.textlength(l, font=fl)) for l, v, _ in rows) + 80))
    if title: pw = max(pw, int(d.textlength(title, font=ft) + 80))
    ph = th + rh * len(rows) + 30
    x0 = {'center': (W - pw) / 2, 'top': (W - pw) / 2, 'right': W - pw - 70, 'left': 70, 'rightlow': W - pw - 70, 'leftlow': 70}[pos]; y0 = H - ph - 190 if pos in ('rightlow', 'leftlow') else 60
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 18, fill=(12, 16, 24, 212), outline=(255, 255, 255, 60), width=2)
    if title:
        d.text((x0 + 36, y0 + 16), title, font=ft, fill=GOLD)
        d.line([x0 + 30, y0 + th + 4, x0 + pw - 30, y0 + th + 4], fill=(242, 196, 90, 120), width=2)
    for k, (lab, val, col) in enumerate(rows):
        y = y0 + th + 16 + k * rh; vw = d.textlength(val, font=fv)
        if compact:
            d.text((x0 + 36, y + 12), lab, font=fl, fill=(185, 190, 200)); d.text((x0 + pw - 36 - vw, y), val, font=fv, fill=col)
        else:
            d.text((x0 + 36, y), lab, font=fl, fill=(185, 190, 200)); d.text((x0 + pw - 36 - vw, y + 34), val, font=fv, fill=col)
        if k < len(rows) - 1:
            d.line([x0 + 30, y + rh - 6, x0 + pw - 30, y + rh - 6], fill=(255, 255, 255, 45), width=1)
    im.save(path); return path
