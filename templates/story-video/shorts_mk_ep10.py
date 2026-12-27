"""10탄 마운자로 약국 쇼츠 1080x1920. 본편 장 영상(sec_NN.mp4, 자막 없음)을 잘라 세로로 배치하고 세로 자막을 따로 넣는다.
결론·주인공 돈 숫자 0개(story-video 4절 6·7항): 돈 숫자가 없는 문장만 고른다."""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); B = f'{D}/../build'; O = f'{D}/out'; os.makedirs(O, exist_ok=True)
FD = os.path.expanduser('~/.cache/slide-video/fonts')
NS = lambda s: ImageFont.truetype(f'{FD}/NotoSansKR-900.ttf', s)
TL = json.load(open(f'{B}/timeline.json')); LN = {l['no']: l for l in TL['lines']}
SC = TL['screens']; SEC = TL['sections']; CUES = json.load(open(f'{B}/subs.json'))
W, H, VY = 1080, 1920, 640
# (문장들, 배지)
SEG = [([35, 36, 37], '9월, 전화가 늘었다'),
       ([39, 40, 41, 42], '처방전 없이 온 손님'),
       ([160, 161, 162, 163], '쉬지 않는 전화'),
       ([167, 168, 169], '1년 수익은 본편에서')]
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def lend(n): return LN[n]['t0'] + LN[n]['dur']
def scr_of(t): return next(s for s in SC if s['start'] <= t < s['end'])
def sec_of(t): return next(i for i, s in enumerate(SEC) if s['start'] - 1e-6 <= t < s['end'])

def overlay(tag, path):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for txt, y, s, c in [('마운자로 파는 동네 약국,', 150, 84, (255, 255, 255)), ('진짜 남을까?', 268, 118, (255, 221, 0))]:
        f = NS(s); x = (W - d.textlength(txt, font=f)) / 2
        d.text((x + 6, y + 8), txt, font=f, fill=(0, 0, 0, 170), stroke_width=11, stroke_fill=(0, 0, 0, 170))
        d.text((x, y), txt, font=f, fill=c, stroke_width=11, stroke_fill=(0, 0, 0))
    f = NS(44); tw = d.textlength(tag, font=f); x = (W - tw - 48) / 2
    d.rounded_rectangle((x, VY - 100, x + tw + 48, VY - 28), 18, fill=(225, 30, 60)); d.text((x + 24, VY - 98), tag, font=f, fill=(255, 255, 255))
    f = NS(30); txt = '※ 공개 자료를 바탕으로 재구성한 가상 인물 이야기입니다'
    d.text(((W - d.textlength(txt, font=f)) / 2, VY + 608 + 18), txt, font=f, fill=(225, 225, 225), stroke_width=3, stroke_fill=(0, 0, 0))
    ov.save(path)

parts, subs, t0, log = [], [], 0.0, []
for k, (ns, tag) in enumerate(SEG):
    a = LN[ns[0]]['t0'] - 0.25; b = lend(ns[-1]) + 0.35
    s0, s1 = scr_of(LN[ns[0]]['t0']), scr_of(lend(ns[-1]) - 0.01)
    va = max(a, s0['start'] + 0.45); vb = min(b, s1['end'] - 0.3)        # 디졸브 프레임 피하기(앞뒤 고정)
    si = sec_of(va); assert si == sec_of(vb); ss = SEC[si]['start']; L = b - a
    log.append((k, ns, round(a, 2), round(L, 2), s0['scr'], s1['scr']))
    ovp = f'{O}/ov{k}.png'; overlay(tag, ovp); out = f'{O}/seg{k}.mov'
    ff('-ss', f'{va - ss:.3f}', '-t', f'{vb - va:.3f}', '-i', f'{B}/out/sec_{si:02d}.mp4',
       '-ss', f'{a:.3f}', '-t', f'{L:.3f}', '-i', f'{B}/out/full.mp4', '-loop', '1', '-i', ovp,
       '-filter_complex',
       f"[0:v]fps=30,tpad=start_duration={va - a:.3f}:start_mode=clone:stop_duration={b - vb:.3f}:stop_mode=clone,trim=duration={L:.3f},split[a1][a2];"
       f"[a1]scale=-2:1920,crop=1080:1920,boxblur=30:4,eq=brightness=-0.28[bg];[a2]scale=1080:-2[fg];[bg][fg]overlay=0:{VY}[m];"
       f"[m][2:v]overlay=0:0,format=yuv420p[v];[1:a]aresample=48000,apad,atrim=duration={L:.3f},afade=t=in:d=0.04,afade=t=out:st={L - 0.12:.3f}:d=0.12[au]",
       '-map', '[v]', '-map', '[au]', '-t', f'{L:.3f}', '-r', '30', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-c:a', 'pcm_s16le', out)
    for c0, c1, txt, no in CUES:
        if no in ns: subs.append((t0 + max(c0 - a, 0), t0 + min(c1 - a, L), txt))
    parts.append(out); t0 += L
open(f'{O}/parts.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
ff('-f', 'concat', '-safe', '0', '-i', f'{O}/parts.txt', '-c', 'copy', f'{O}/joined.mov')

BAD_HEAD = ('씨', '씨는', '씨가', '씨의', '씨에게', '씨를')
def wrap(s, m=13):
    w = s.split(); best = None
    if len(s) <= m: return [s]
    for i in range(1, len(w)):
        l1, l2 = ' '.join(w[:i]), ' '.join(w[i:])
        if w[i] in BAD_HEAD or len(w[i - 1]) == 1 or len(w[i]) == 1: continue
        sc = abs(len(l1) - len(l2)) + (100 if max(len(l1), len(l2)) > m + 4 else 0)
        if best is None or sc < best[0]: best = (sc, [l1, l2])
    return best[1] if best else [s]
def ts(x): return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'
ass = ['[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {W}', f'PlayResY: {H}', 'WrapStyle: 2', '', '[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       'Style: S,Noto Sans KR Black,76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,6,2,8,100,100,1340,1',
       '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
for a, b, t in subs: ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},S,,0,0,0,,{{\\fad(50,50)}}" + r'\N'.join(wrap(t)))
open(f'{O}/subs.ass', 'w').write('\n'.join(ass) + '\n')
# 음량: 측정 → 고정 이득 + 리미터
ff('-i', f'{O}/joined.mov', '-vf', f"ass={O}/subs.ass:fontsdir={FD}", '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
   '-c:a', 'pcm_s16le', f'{O}/burn.mov')
m = subprocess.run(['ffmpeg', '-i', f'{O}/burn.mov', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
import re
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m)[-1]); g = -14.0 - I
ff('-i', f'{O}/burn.mov', '-c:v', 'copy', '-af', f'volume={g:.2f}dB,alimiter=limit=0.85:level=false', '-c:a', 'aac', '-b:a', '192k',
   '-movflags', '+faststart', f'{O}/10탄_마운자로_쇼츠_시안.mp4')
print('segments', log, 'total', round(t0, 2), 'gain', round(g, 2))
