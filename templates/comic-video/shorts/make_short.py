"""쇼츠(9:16): 본편 구간 이어 붙이기. 위 제목 + 빨간 태그 + 가운데 16:9 그림 + 흰 상자 자막 + 배경음악. 결말은 숨기고 질문으로 끝냄."""
import subprocess, re
from PIL import Image, ImageDraw, ImageFont
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = f'{ROOT}/build/out'; S = f'{ROOT}/shorts'; FD = os.path.expanduser('~/.cache/slide-video/fonts')
BGM = f'{ROOT}/bgm/B_n.wav'
W, H, VY = 1080, 1920, 660
YEL, WHT, BLK = (255, 221, 0), (255, 255, 255), (0, 0, 0)
DH = lambda s: ImageFont.truetype(f'{FD}/DoHyeon-Regular.ttf', s)
NS = lambda s: ImageFont.truetype(f'{FD}/NotoSansKR-900.ttf', s)
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
cues = []
for b in open(f'{B}/subs.srt', encoding='utf-8').read().strip().split('\n\n'):
    l = b.split('\n'); a, e = re.findall(r'(\d+):(\d+):(\d+),(\d+)', l[1])
    t = lambda x: int(x[0])*3600 + int(x[1])*60 + int(x[2]) + int(x[3])/1000
    cues.append((t(a), t(e), ' '.join(l[2:])))
def rng(first, last):
    i = next(k for k, c in enumerate(cues) if c[2].startswith(first))
    j = next(k for k, c in enumerate(cues) if k >= i and c[2].startswith(last))
    return cues[i][0], cues[j][1], cues[i:j + 1]
TITLE = [('무인매장 1년,', 150, 112, WHT), ('통장에 남은 돈은?', 280, 124, YEL)]
SEGS = [('인건비가 안 들잖아', '한 번쯤 이런 말을', '앉아서 돈 버는 가게?'),
        ('결제 알림이', '봐', '오픈 첫날 밤'),
        ('한 달 뒤', '남기는커녕', '첫 달 정산서'),
        ('밤 11시', '그냥 가도 돼요?', '새벽 2시의 알림'),
        ('알바 한 명 없이', '지훈 씨의 통장에는', '결과는 본편에서 공개')]
PRE, POST = 0.15, 0.35
parts, subs, t0 = [], [], 0.0
for i, (f, l, tag) in enumerate(SEGS):
    a, b, cs = rng(f, l); a -= PRE; b += (0.25 if i == len(SEGS) - 1 else POST); L = b - a
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for txt, y, s, c in TITLE:
        fo = DH(s); x = (W - d.textlength(txt, font=fo)) / 2
        d.text((x + 6, y + 8), txt, font=fo, fill=(0, 0, 0, 170), stroke_width=11, stroke_fill=(0, 0, 0, 170))
        d.text((x, y), txt, font=fo, fill=c, stroke_width=11, stroke_fill=BLK)
    fo = NS(44); tw = d.textlength(tag, font=fo); x = (W - tw - 48) / 2
    d.rounded_rectangle((x, VY - 96, x + tw + 48, VY - 24), 18, fill=(225, 30, 60)); d.text((x + 24, VY - 94), tag, font=fo, fill=WHT)
    fo = NS(34); txt = '※ 공개 자료를 바탕으로 재구성한 이야기입니다'; d.text(((W - d.textlength(txt, font=fo)) / 2, H - 140), txt, font=fo, fill=(220, 220, 220), stroke_width=3, stroke_fill=BLK)
    im.save(f'{S}/ov{i}.png')
    out = f'{S}/seg{i}.mov'
    ff('-ss', f'{a:.3f}', '-t', f'{L:.3f}', '-f', 'concat', '-safe', '0', '-i', f'{B}/seq.txt', '-loop', '1', '-i', f'{S}/ov{i}.png',
       '-filter_complex', f"[0:v]fps=30,scale=1920:1080,setsar=1,split[a1][a2];[a1]scale=-2:1920,crop=1080:1920,boxblur=30:4,eq=brightness=-0.25[bg];"
       f"[a2]scale=1080:-2[fg];[bg][fg]overlay=0:{VY}[m];[m][1:v]overlay=0:0,format=yuv420p[v];"
       f"[0:a]aresample=48000,aformat=channel_layouts=stereo,apad,afade=t=in:d=0.05,afade=t=out:st={L-0.12:.3f}:d=0.12[a]",
       '-map', '[v]', '-map', '[a]', '-t', f'{L:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'pcm_s16le', out)
    for ca, cb, ct in cs: subs.append((t0 + ca - a, t0 + cb - a, ct.replace('"', '').replace("'", '').rstrip('.,')))
    parts.append(out); t0 += L
open(f'{S}/parts.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
ff('-f', 'concat', '-safe', '0', '-i', f'{S}/parts.txt', '-c', 'copy', f'{S}/joined.mov')
def ts(x): return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
def hl(s): return re.sub(r'([\d,]+(?:만|천)?\s?(?:\d천\s)?원|[\d,]+시간|\d+분|\d+년|한 달에 8만 원)', r'{\\c&H0033CCFF&}\1{\\c&H00271811&}', s)
ass = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', 'WrapStyle: 0', '', '[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       'Style: Sub,Noto Sans KR Black,62,&H00271811,&H00271811,&H00FFFFFF,&H00FFFFFF,0,0,0,0,100,100,0,0,3,20,0,8,60,60,1350,1', '', '[Events]',
       'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
for a, b, x in subs: ass.append(f'Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,{hl(x)}')
open(f'{S}/short.ass', 'w', encoding='utf-8').write('\n'.join(ass) + '\n')
T = dur(f'{S}/joined.mov')
ff('-i', f'{S}/joined.mov', '-stream_loop', '-1', '-i', BGM,
   '-filter_complex', f"[0:v]ass={S}/short.ass:fontsdir={FD}[v];[0:a]asplit=2[n1][n2];"
   f"[1:a]atrim=0:{T:.3f},volume=0.5,afade=t=out:st={T-1.5:.3f}:d=1.5[m];[m][n1]sidechaincompress=threshold=0.02:ratio=6:attack=80:release=900[dk];"
   f"[n2][dk]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,adeclick,alimiter=limit=0.89[a]",
   '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
   '-movflags', '+faststart', f'{S}/short.mp4')
print('total', round(T, 1))
