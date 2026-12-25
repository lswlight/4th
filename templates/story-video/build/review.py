"""검토 자료: out/review/ 에 전 장면 시트(JPEG, 40화면씩), 장 카드 시트, 측정표
    python3 review.py   (render.py final 뒤)"""
import json, os, re, subprocess
from PIL import Image, ImageDraw
from gfxlib import F
D = os.path.dirname(os.path.abspath(__file__)); O = f'{D}/out/review'; os.makedirs(f'{O}/fr', exist_ok=True)
TL = json.load(open(f'{D}/timeline.json')); cues = json.load(open(f'{D}/subs.json'))
V = f'{D}/out/full.mp4'
def mmss(t): return f'{int(t // 60)}:{t % 60:05.2f}'
def frame(t, o): subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.2f}', '-i', V, '-frames:v', '1', '-vf', 'scale=640:360', o], check=True)
sc = TL['screens']; tw, th, lab = 640, 360, 64; cols, rows = 4, 10
for p in range((len(sc) + cols * rows - 1) // (cols * rows)):
    part = sc[p * cols * rows:(p + 1) * cols * rows]
    sh = Image.new('RGB', (cols * tw, rows * (th + lab)), (250, 250, 250)); d = ImageDraw.Draw(sh)
    for i, x in enumerate(part):
        L = x['end'] - x['start']; t = x['start'] + (L * 0.8 if x['kind'] == '그래픽' else L * 0.5)
        fp = f'{O}/fr/{x["scr"]}.jpg'; frame(t, fp)
        X, Y = (i % cols) * tw, (i // cols) * (th + lab)
        sh.paste(Image.open(fp), (X, Y + lab))
        sub = next((c[2] for c in cues if c[0] <= t <= c[1]), '')
        d.text((X + 8, Y + 6), f'화면 {x["scr"]} · {x["img"]} · {mmss(x["start"])} · {L:.1f}초 · 줄 {",".join(map(str, x["lines"]))}', font=F(700, 22), fill=(20, 20, 30))
        d.text((X + 8, Y + 34), sub[:30], font=F(500, 20), fill=(90, 90, 100))
    sh.save(f'{O}/10탄_전장면시트_{p + 1}.jpg', quality=82)
# 장 카드
cards = [s for s in TL['sections'] if 'card' in s]
sh = Image.new('RGB', (3 * tw, 3 * th))
for i, s in enumerate(cards):
    fp = f'{O}/fr/card_{i}.jpg'; frame((s['card'][0] + s['card'][1]) / 2, fp); sh.paste(Image.open(fp), ((i % 3) * tw, (i // 3) * th))
sh.save(f'{O}/10탄_장카드.jpg', quality=85)
print('시트', len(os.listdir(O)) - 1)
