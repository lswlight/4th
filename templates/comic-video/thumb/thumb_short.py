"""쇼츠 표지 1080x1920: 실사 썸네일(R1/R2)에서 인물 쪽을 세로로 잘라 위에 큰 글씨 + 알약."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import os
FD = os.path.expanduser('~/.cache/slide-video/fonts')
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'img')
NS = lambda s: ImageFont.truetype(f'{FD}/NotoSansKR-900.ttf', s)
W, H = 1080, 1920
YEL, WHT, BLK = (255, 214, 0), (255, 255, 255), (0, 0, 0)
def make(src, cx, out):
    im = Image.open(f'{IMG}/{src}').convert('RGB')
    cw = 700; x0 = im.width - cw
    fg = im.crop((x0, 0, x0 + cw, im.height)); k = W / cw; fg = fg.resize((W, int(im.height * k)), Image.LANCZOS)
    fg = ImageEnhance.Contrast(fg).enhance(1.08)
    bg = Image.new('RGB', (W, H), (10, 18, 34)); fy = H - fg.height
    m = Image.new('L', (1, fg.height))
    for y in range(fg.height): m.putpixel((0, y), int(255 * min(1, y / 90)))
    bg.paste(fg, (0, fy), m.resize((W, fg.height))); im = bg
    d = ImageDraw.Draw(im); y = 90
    for t, s, c in [('무인매장,', 160, WHT), ('1년 해보니', 190, YEL)]:
        f = NS(s); x = (W - d.textlength(t, font=f)) / 2
        d.text((x + 6, y + 8), t, font=f, fill=BLK, stroke_width=14, stroke_fill=BLK)
        d.text((x, y), t, font=f, fill=c, stroke_width=14, stroke_fill=BLK); y += int(s * 1.25)
    pill = '30대 직장인 부업 정산'; f = NS(56); tw = d.textlength(pill, font=f); x = (W - tw - 80) / 2
    d.rounded_rectangle((x, y + 20, x + tw + 80, y + 120), 24, fill=(15, 25, 45), outline=(200, 200, 210), width=4)
    d.text((x + 40, y + 30), pill, font=f, fill=WHT)
    im.save(out, quality=95)
make('R1.png', 1110, 'short_R1.jpg')
