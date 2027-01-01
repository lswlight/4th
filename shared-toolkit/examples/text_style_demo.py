#!/usr/bin/env python3
"""이라도시 채널 글자 기준(Pretendard Black, Lee 2027-01-01 확정)으로 1920x1080 견본을 그린다. (무료: Pillow)

사용: python3 text_style_demo.py <Pretendard-Black.ttf 또는 .otf> <나올 폴더> [민이 장면 배경.png] [썸네일 배경.png]
  나오는 것: <나올 폴더>/민이장면_견본.png, 썸네일_견본.jpg
  배경이 없으면 어두운 바탕에 민이 자리만 표시한다.

원본 값(1번 저장소, 바꾸지 않고 옮김)
  민이 장면: episodes/공공기관이전_티어표/조립/전체/build.py 의 host 장면, style.css 의 .st
    - 글꼴 Pretendard Black(900), 줄 높이 1.1, 자간 -0.03em
    - 외곽선: CSS -webkit-text-stroke 26px #0b0f1e + paint-order stroke fill
      (가운데 걸친 26px 선을 글자 뒤에 그리므로 밖으로 보이는 두께는 13px → Pillow stroke_width=13)
    - 첫 줄 노란색 #ffd42e 최대 210px, 둘째 줄 흰색 #ffffff 최대 180px, 폭 1010px 안에 맞춤
      크기 = min(최대, int(100 * 1010 / (100px 글꼴로 잰 글자 폭)))
    - 왼쪽 x=80, 첫 줄 위 y=130, 다음 줄은 y += 글자크기 * 1.32
    - 그림자 없음. 나타날 때 왼쪽에서 160px 밀려 들어옴(0.26초, back.out(1.5)), 'tok' 효과음
  썸네일: episodes/공공기관이전_티어표/썸네일/썸네일_2판.py 의 1안(Lee 확정)
    - 주제 딱지: (60,60), 112px, 노란 바탕 #ffd600, 글자 #111111, 모서리 18, 좌우 여백 35
    - 큰 글자: 왼쪽 위 정렬 x=60, 노란 #ffd600 최대 230 (y=275), 흰색 최대 210 (y=545), 폭 1130 안
    - 외곽선 16px #05070f, 그 뒤에 같은 색 그림자 글자(오른쪽 7, 아래 9, 외곽선 20, 흐림 없음)
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont


def spaced(d, xy, s, f, fill, stroke, edge, track=-0.03):
    """자간(-0.03em)을 주고 외곽선을 먼저 모두 그린 뒤 글자를 그린다(paint-order: stroke fill)."""
    x0, y0 = xy; step = track * f.size
    for pas in (0, 1):
        x = x0
        for ch in s:
            if pas == 0: d.text((x, y0), ch, font=f, fill=edge, stroke_width=stroke, stroke_fill=edge)
            else: d.text((x, y0), ch, font=f, fill=fill)
            x += f.getlength(ch) + step


def mina_scene(FP, bg=None):
    im = Image.open(bg).convert("RGB").resize((1920, 1080)) if bg else None
    if im is None:
        im = Image.new("RGB", (1920, 1080), (17, 24, 47)); d = ImageDraw.Draw(im)
        d.rectangle((1150, 140, 1820, 1080), fill=(48, 56, 82))
        d.text((1485, 600), "민이 자리", font=ImageFont.truetype(FP, 56), fill=(120, 130, 160), anchor="mm")
    d = ImageDraw.Draw(im); F100 = ImageFont.truetype(FP, 100)
    y = 130
    for tx, c, mx in (("연봉 1억 3천", "#ffd42e", 210), ("그래도 떠난다?", "#ffffff", 180)):
        fs = min(mx, int(100 * 1010 / F100.getlength(tx)))
        spaced(d, (80, y), tx, ImageFont.truetype(FP, fs), c, 13, "#0b0f1e")
        y += int(fs * 1.32)
    return im


def thumb(FP, bg=None):
    im = Image.open(bg).convert("RGB").resize((1920, 1080)) if bg else Image.new("RGB", (1920, 1080), (40, 44, 56))
    d = ImageDraw.Draw(im); K = "#05070f"
    f = ImageFont.truetype(FP, 112); w = f.getlength("공공기관 지방 이전")
    d.rounded_rectangle((60, 60, 60 + w + 70, 60 + 112 * 1.42), 18, fill="#ffd600")
    d.text((95, 60 + 112 * .71), "공공기관 지방 이전", font=f, fill="#111111", anchor="lm")
    for t, y, mx, c in (("연봉 1억 3천", 275, 230, "#ffd600"), ("그래도 떠난다?", 545, 210, "#ffffff")):
        while ImageFont.truetype(FP, mx).getlength(t) > 1130: mx -= 2
        f = ImageFont.truetype(FP, mx)
        d.text((67, y + 9), t, font=f, fill=K, stroke_width=20, stroke_fill=K, anchor="lt")
        d.text((60, y), t, font=f, fill=c, stroke_width=16, stroke_fill=K, anchor="lt")
    return im


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    FP, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    mina_scene(FP, sys.argv[3] if len(sys.argv) > 3 else None).save(os.path.join(out, "민이장면_견본.png"))
    t = thumb(FP, sys.argv[4] if len(sys.argv) > 4 else None)
    t.save(os.path.join(out, "썸네일_견본.jpg"), quality=94)   # 확정본과 같이 1920x1080 JPG 품질 94
    print("저장:", out)


if __name__ == "__main__":
    main()
