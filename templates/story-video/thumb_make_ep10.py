"""10탄 마운자로 약국 썸네일 1280x720 시안: 29b(마운자로 상자) 위 왼쪽 정렬 3줄, 돈 숫자 빨간 박스 흰 글자 가운데."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
FD = os.path.expanduser('~/.cache/slide-video/fonts')
NS = lambda s: ImageFont.truetype(f'{FD}/NotoSansKR-900.ttf', s)
W, H = 1280, 720
WHT, YEL, RED, BLK = (255, 255, 255), (255, 214, 0), (226, 30, 30), (0, 0, 0)

def make(out, third='남은 돈은?', zoom=1.3, xo=0, yo=150):
    im = Image.open(f'{D}/../images/29b.png').convert('RGB')
    r = W * zoom / im.width; im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    x0, y0 = xo, yo
    im = im.crop((x0, y0, x0 + W, y0 + H)); im = ImageEnhance.Contrast(im).enhance(1.06)
    g = Image.new('L', (W, 1))
    for x in range(W): g.putpixel((x, 0), int(225 * max(0, 1 - x / (W * 0.50)) ** 1.2))
    im = Image.composite(Image.new('RGB', (W, H), (10, 18, 34)), im, g.resize((W, H)))
    d = ImageDraw.Draw(im); X = 46

    def txt(y, t, size, col):
        f = NS(size)
        d.text((X + 5, y + 7), t, font=f, fill=BLK, stroke_width=11, stroke_fill=BLK)
        d.text((X, y), t, font=f, fill=col, stroke_width=11, stroke_fill=BLK)
        return d.textbbox((X, y), t, font=f, stroke_width=11)

    b = txt(50, '마운자로 약국', 84, WHT)
    f = NS(118); t = '매출 1억?'
    bb = d.textbbox((0, 0), t, font=f); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    by = b[3] + 26; pad = 26
    d.rectangle((X, by, X + tw + pad * 2, by + th + pad * 2), fill=RED, outline=BLK, width=6)
    d.text((X + pad - bb[0], by + pad - bb[1]), t, font=f, fill=WHT)
    txt(by + th + pad * 2 + 22, third, 96, YEL)
    im.save(out, quality=95)

if __name__ == '__main__':
    V = [('약사 몫은?', 'A1'), ('통장엔 얼마?', 'A2'), ('진짜 남을까?', 'A3'), ('1년 장부 공개', 'A4')]
    for t, k in V: make(f'{D}/10탄_썸네일_{k}.jpg', t)
    sh = Image.new('RGB', (1280, 720))
    for i, (t, k) in enumerate(V):
        sh.paste(Image.open(f'{D}/10탄_썸네일_{k}.jpg').resize((640, 360)), ((i % 2) * 640, (i // 2) * 360))
    sh.save(f'{D}/10탄_썸네일_A_문구4안.jpg', quality=92)
