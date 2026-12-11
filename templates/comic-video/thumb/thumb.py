"""롱폼 썸네일 1280x720: 1·2·3탄과 같은 틀(왼쪽 어두운 그라데이션 + 큰 글씨 2줄 + 알약)."""
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
import os
FD = os.path.expanduser('~/.cache/slide-video/fonts')
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'img')
NS = lambda s: ImageFont.truetype(f'{FD}/NotoSansKR-900.ttf', s)
W, H = 1280, 720
YEL, WHT, RED, GRN, BLK = (255, 214, 0), (255, 255, 255), (255, 70, 50), (120, 230, 140), (0, 0, 0)


def make(src, flip, lines, pill, out, shift=0, y0=70, ps=36, box=None):
    """box=(x0, y0, x1, y1) 0~1 비율: 먼저 그 영역만 잘라 키운다(인물이 작게 나온 실사 사진용)."""
    im = Image.open(f'{IMG}/{src}').convert('RGB')
    if box: im = im.crop(tuple(int(v * s) for v, s in zip(box, (im.width, im.height) * 2)))
    if flip: im = ImageOps.mirror(im)
    r = max(W / im.width, H / im.height); im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    x0 = max(0, min(im.width - W, (im.width - W) // 2 + shift)); im = im.crop((x0, (im.height - H) // 2, x0 + W, (im.height - H) // 2 + H))
    im = ImageEnhance.Contrast(im).enhance(1.08)
    g = Image.new('L', (W, 1))
    for x in range(W): g.putpixel((x, 0), int(235 * max(0, 1 - x / (W * 0.62)) ** 1.3))
    im = Image.composite(Image.new('RGB', (W, H), (10, 18, 34)), im, g.resize((W, H)))
    d = ImageDraw.Draw(im); y = y0
    for parts, size in lines:
        f = NS(size); x = 50
        for t, c in parts:
            d.text((x + 5, y + 7), t, font=f, fill=BLK, stroke_width=12, stroke_fill=BLK)
            d.text((x, y), t, font=f, fill=c, stroke_width=12, stroke_fill=BLK)
            x += d.textlength(t, font=f)
        y += int(size * 1.22)
    if not pill:
        im.save(out, quality=95); return
    f = NS(ps); tw = d.textlength(pill, font=f); k = ps / 36
    d.rounded_rectangle((50, y + 22, 50 + tw + 50 * k, y + 22 + 70 * k), 16 * k, fill=(15, 25, 45), outline=(200, 200, 210), width=3)
    d.text((50 + 25 * k, y + 22 + 8 * k), pill, font=f, fill=WHT)
    im.save(out, quality=95)


make('T.png', False, [([('무인매장,', WHT)], 138), ([('1년 해보니', YEL)], 172)], '30대 직장인 부업 정산', 'thumb_A.jpg', y0=90, ps=52)
make('T.png', False, [([('무인매장 1년', WHT)], 130), ([('월 8만 원', YEL)], 172)], '7,000만 원 넣고 680시간', 'thumb_B.jpg', y0=90, ps=52)
make('T.png', False, [([('사람은 없는데', WHT)], 108), ([('일은 왜 많지?', YEL)], 118)], '무인매장 1년 정산', 'thumb_C.jpg', y0=100, ps=52)
make('T.png', False, [([('알바 없는 가게,', WHT)], 100), ([('알바는 나였다', YEL)], 120)], '무인매장 1년 정산', 'thumb_D.jpg', y0=100, ps=52)
make('R1.png', False, [([('무인매장,', WHT)], 132), ([('1년 해보니', YEL)], 156)], '30대 직장인 부업 정산', 'thumb_R1.jpg', y0=90, ps=52)
