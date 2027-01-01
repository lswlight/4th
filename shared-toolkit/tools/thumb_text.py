#!/usr/bin/env python3
"""썸네일 글자 얹기 (무료: Pillow). 그림은 글자 없이 만들고, 글자는 이 스크립트로 얹는다.

이라도시 썸네일 규칙(1번 저장소 CLAUDE.md "썸네일 규칙")을 따른다.
  - 사람은 오른쪽, 글자는 왼쪽. 왼쪽 정렬 최대 3줄.
  - 핵심 문구는 위쪽 3분의 1에(아래 절반을 가려도 통해야 함).
  - 오른쪽 아래는 영상 길이 표시가 덮으니 비운다.
  - 320x180으로 줄인 미리보기도 함께 저장해 읽히는지 본다.

사용:
  python3 thumb_text.py 그림.png 결과.png "첫 줄" "[강조]할 둘째 줄" "셋째 줄"
  [ ] 로 감싼 낱말은 노란색으로 칠한다.
  --font 경로   (기본 ~/.cache/slide-video/fonts/NotoSansKR-900.ttf)
  --size 1280x720 (롱폼 기본) / 1080x1920 (쇼츠 표지)
"""
import os, re, sys

from PIL import Image, ImageDraw, ImageFont


def parse(argv):
    font = "~/.cache/slide-video/fonts/NotoSansKR-900.ttf"
    size = (1280, 720)
    rest = []
    i = 0
    while i < len(argv):
        if argv[i] == "--font":
            font = argv[i + 1]; i += 2
        elif argv[i] == "--size":
            w, h = argv[i + 1].lower().split("x"); size = (int(w), int(h)); i += 2
        else:
            rest.append(argv[i]); i += 1
    return os.path.expanduser(font), size, rest


def cover(img, size):
    W, H = size
    r = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    x, y = (img.width - W) // 2, (img.height - H) // 2
    return img.crop((x, y, x + W, y + H))


def main():
    font_path, size, rest = parse(sys.argv[1:])
    if len(rest) < 3 or len(rest) > 5:
        print(__doc__); sys.exit(2)
    src, out, lines = rest[0], rest[1], rest[2:]
    W, H = size
    img = cover(Image.open(src).convert("RGB"), size)
    d = ImageDraw.Draw(img)
    fs = int(H * (0.15 if W > H else 0.075))
    font = ImageFont.truetype(font_path, fs)
    x, y = int(W * 0.05), int(H * (0.07 if W > H else 0.12))
    stroke = max(6, fs // 10)
    right_edge = 0
    for line in lines:
        cx = x
        for part in re.split(r"(\[[^\]]+\])", line):
            if not part:
                continue
            hot = part.startswith("[")
            t = part.strip("[]")
            d.text((cx, y), t, font=font, fill=(255, 214, 0) if hot else (255, 255, 255),
                   stroke_width=stroke, stroke_fill=(0, 0, 0))
            cx += d.textlength(t, font=font)
        right_edge = max(right_edge, cx)
        y += int(fs * 1.12)
    img.save(out, quality=95)
    small = out.rsplit(".", 1)[0] + "_320x180." + out.rsplit(".", 1)[1]
    img.resize((320, round(320 * H / W)), Image.LANCZOS).save(small, quality=90)
    if right_edge > W * 0.6:
        print("경고: 글자가 화면 가운데를 넘어 오른쪽(사람 자리)까지 갑니다. 줄을 짧게 하세요.")
    if y > H * 0.75:
        print("경고: 글자가 아래쪽까지 내려갑니다. 핵심 문구는 위쪽 3분의 1에 둡니다.")
    print(f"완성: {out}, 미리보기: {small}")


if __name__ == "__main__":
    main()
