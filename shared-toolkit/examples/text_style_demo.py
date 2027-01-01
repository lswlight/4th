#!/usr/bin/env python3
"""이라도시 민이 장면 글자 기준(달성새벽시장 1편, 2027-01-01)을 그대로 따라 그린 1920x1080 견본. (무료: Pillow)

사용: python3 text_style_demo.py <나올 파일.png> [글꼴 파일] [배경 사진]
  글꼴 파일 기본값: /usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc (우분투, 데비안의 fonts-noto-cjk 꾸러미)
  .ttc 면 index=1(Noto Sans CJK KR Bold)을 쓴다. Pretendard 같은 .ttf/.otf 를 주면 그 글꼴로 그린다.
  배경 사진이 없으면 어두운 회색 바탕에 왼쪽 화면 자리(960x540)와 오른쪽 민이 자리만 표시한다.

글자 규칙(원본: 1번 저장소 episodes/달성새벽시장_민이/조립/1편.py 의 text(), fit(), over()):
  - 글꼴 Noto Sans CJK KR Bold, 외곽선 두께 = max(4, 글자크기 // 14), 외곽선 색 (10,12,20), 그림자 없음
  - 핵심 문구 노란색 #FFD84A, 작은 설명 흰색, 가운데 맞춤
  - 민이 장면: 왼쪽 화면 (60,60) 960x540, 흰 테두리 5px, 모서리 28. 글자는 x=540 가운데, 폭 1000 안에서 가장 크게
      한 줄만: 최대 190, y=765 / 두 줄만: 최대 180, y=725, 935 / 두 줄+설명: 최대 158, y=700, 870, 설명 y=1005 (최대 84)
      한 줄+설명: 설명 y=945
  - 민이가 없는 전체 화면: 핵심 문구 폭 1700 안에서 최대 230, y=200 (가운데), 설명 84, y=390
"""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = sys.argv[2] if len(sys.argv) > 2 else "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
F = lambda s: ImageFont.truetype(FONT, s, index=1) if FONT.endswith(".ttc") else ImageFont.truetype(FONT, s)
YEL, WHT, EDGE = "#FFD84A", "white", (10, 12, 20)


def text(d, xy, s, sz, col=WHT):
    d.text(xy, s, font=F(sz), fill=col, anchor="mm", stroke_width=max(4, sz // 14), stroke_fill=EDGE)


def fit(s, w, mx):
    while max(F(mx).getlength(x) for x in s.split("\n")) > w: mx -= 2
    return mx


def mini_scene(im, main, sub=""):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((58, 58, 1022, 602), 28, outline="white", width=5)
    q = main.split("\n"); z = fit(main, 1000, 190 if len(q) == 1 else 180 if not sub else 158)
    ys = {(1, 0): [765], (1, 1): [765], (2, 0): [725, 935], (2, 1): [700, 870]}[len(q), int(bool(sub))]
    for y, x in zip(ys, q): text(d, (540, y), x, z, YEL)
    if sub: text(d, (540, 945 if len(q) == 1 else 1005), sub, fit(sub, 1000, 84))
    return z


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    if len(sys.argv) > 3:
        im = Image.open(sys.argv[3]).convert("RGB").resize((1920, 1080))
    else:
        im = Image.new("RGB", (1920, 1080), (38, 40, 48)); d = ImageDraw.Draw(im)
        d.rectangle((60, 60, 1020, 600), fill=(70, 74, 86)); d.rectangle((1120, 80, 1860, 1080), fill=(56, 60, 70))
        d.text((540, 330), "왼쪽 화면 자리 960x540", font=F(40), fill=(150, 154, 166), anchor="mm")
        d.text((1490, 560), "민이 자리 (손, 얼굴 안 가리기)", font=F(40), fill=(150, 154, 166), anchor="mm")
    z = mini_scene(im, "백만 원은\n벌까?", "재료비 절반 가정")
    im.save(sys.argv[1]); print(f"저장: {sys.argv[1]} (핵심 문구 {z}px, 외곽선 {max(4, z // 14)}px)")


if __name__ == "__main__":
    main()
