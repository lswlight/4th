"""장 전환 카드(3초): 남색 배경, 주황 'N장', 흰 제목 → out/card_<장>.mp4"""
import subprocess
from PIL import Image, ImageDraw
from common import font, W, H, FPS
import os
D = os.path.dirname(os.path.abspath(__file__)); OUT = f'{D}/out'
DUR, BG, ACC = 3.0, '0x14213D', (232, 168, 103)
TITLES = {'1장': "7,000만 원으로 산 '자동 수익'", '2장': '오픈 첫 달, 키오스크가 알아서 돈을 벌었다', '3장': '무인매장의 유일한 직원',
          '4장': '매달 700만 원이 들어와서 680만 원이 나갔다', '5장': '새벽 2시의 알림', '6장': '여름의 매출, 겨울의 경쟁자',
          '7장': '직장인 사장이 챙겨야 할 것들', '8장': '1년 결산 : 680시간과 바꾼 돈', '엔딩': '자동 수익은 없었다'}


def card(ch, title):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f1 = font('NotoSansKR-700.ttf', 54); sz = 104
    while d.textlength(title, font=font('NotoSansKR-900.ttf', sz)) > 1700: sz -= 4
    f2 = font('NotoSansKR-900.ttf', sz)
    w1, w2 = d.textlength(ch, font=f1), d.textlength(title, font=f2); y1 = H // 2 - 130
    d.text(((W - w1) / 2, y1), ch, font=f1, fill=ACC)
    d.rectangle([(W - 110) / 2, y1 + 92, (W + 110) / 2, y1 + 96], fill=ACC)
    d.text(((W - w2) / 2, y1 + 128), title, font=f2, fill=(255, 255, 255))
    png = f'{OUT}/card_{ch}.png'; img.save(png); out = f'{OUT}/card_{ch}.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'color=c={BG}:s={W}x{H}:r={FPS}:d={DUR}',
                    '-loop', '1', '-t', str(DUR), '-i', png, '-f', 'lavfi', '-t', str(DUR), '-i', 'anullsrc=r=44100:cl=stereo',
                    '-filter_complex', f'[1]format=rgba,fade=in:st=0.15:d=0.35:alpha=1,fade=out:st={DUR - 0.45}:d=0.35:alpha=1[t];'
                    f'[0][t]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-crf', '18',
                    '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), out], check=True)
    return out


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for ch, t in TITLES.items(): print(card(ch, t))
