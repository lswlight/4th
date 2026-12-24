"""모션그래픽 공용: 1920x1080, 위 15%·아래 자막 자리(y>880) 비움, 보조 글씨 34px 이상(조립-6)"""
import math, os, subprocess
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1920, 1080, 30
FD = os.path.expanduser('~/.cache/slide-video/fonts')
BG1, BG2 = (17, 27, 48), (24, 38, 64)
WHITE, SUB, DIM = (244, 244, 246), (190, 198, 212), (95, 108, 130)
GOLD, ORANGE, RED, GREEN, BLUE, GREY = (242, 196, 90), (232, 150, 95), (235, 110, 95), (140, 205, 150), (120, 170, 230), (120, 128, 142)
TOP, BOT, MX = 175, 860, 150   # 제목 위치(위 15% 아래), 내용 아래 끝(자막 자리 위), 좌우 여백
_fc = {}


def F(w, s):
    k = (w, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(f'{FD}/NotoSansKR-{w}.ttf', s)
    return _fc[k]


def ease(x):  # ease-out
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def prog(t, t0, d=0.6): return ease((t - t0) / d)


def man(v):
    """만 원 단위 값 → '2억 7,800만' / '4,382만' / '−518만'"""
    v = int(round(v)); s = '−' if v < 0 else ''; v = abs(v)
    if v >= 10000:
        e, r = divmod(v, 10000)
        return f'{s}{e}억' + (f' {r:,}만' if r else '')
    return f'{s}{v:,}만'


_bg = None


def canvas():
    global _bg
    if _bg is None:
        im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            k = y / H; d.line([(0, y), (W, y)], fill=tuple(int(BG1[i] * (1 - k) + BG2[i] * k) for i in range(3)))
        _bg = im
    im = _bg.copy(); return im, _Draw(im)


class _Draw:
    """ImageDraw 대신: 글자 투명도(페이드)가 먹도록 반투명 글자는 따로 그려 합성"""
    def __init__(self, im): self.im = im; self.d = ImageDraw.Draw(im, 'RGBA')

    def __getattr__(self, k): return getattr(self.d, k)

    def text(self, xy, s, fill=None, font=None, anchor=None, **kw):
        if fill is None or len(fill) < 4 or fill[3] >= 255:
            return self.d.text(xy, s, fill=fill, font=font, anchor=anchor, **kw)
        if fill[3] <= 0: return
        x0, y0, x1, y1 = self.d.textbbox(xy, s, font=font, anchor=anchor, **kw)
        x0, y0 = int(x0) - 2, int(y0) - 2; x1, y1 = int(x1) + 2, int(y1) + 2
        m = Image.new('L', (x1 - x0, y1 - y0), 0)
        ImageDraw.Draw(m).text((xy[0] - x0, xy[1] - y0), s, fill=255, font=font, anchor=anchor, **kw)
        m = m.point(lambda v: v * fill[3] // 255)
        self.im.paste(Image.new('RGB', m.size, tuple(fill[:3])), (x0, y0), m)


def ctext(d, x, y, s, f, fill, anchor='mm'):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)


def title(d, s, t=1.0, sub=None):
    a = int(255 * prog(t, 0, 0.4))
    ctext(d, W / 2, TOP + 30, s, F(900, 60), WHITE + (a,))
    if sub: ctext(d, W / 2, TOP + 98, sub, F(500, 36), SUB + (a,))


def box(d, xy, fill=(255, 255, 255, 18), outline=(255, 255, 255, 60), r=22, w=2):
    d.rounded_rectangle(xy, r, fill=fill, outline=outline, width=w)


def alpha(c, a): return tuple(c[:3]) + (int(max(0, min(1, a)) * 255),)


def render(name, dur, draw, out_dir):
    """draw(d, im, t) 를 프레임마다 불러 mp4로"""
    n = int(round(dur * FPS)); out = f'{out_dir}/{name}.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    for k in range(n):
        im, d = canvas(); draw(d, im, k / FPS); p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); return out
