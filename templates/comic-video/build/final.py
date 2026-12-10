"""오프닝 + (카드 + 장) 이어 붙이고 자막·배경음악(bgm/A_n.wav·B_n.wav, 나레이션 때 자동으로 줄임) → out/full.mp4"""
import json, os, subprocess
from common import dur, F, CHS, ROOT
D = os.path.dirname(os.path.abspath(__file__)); OUT = f'{D}/out'
BGM = [f'{ROOT}/bgm/A_n.wav', f'{ROOT}/bgm/B_n.wav']  # 배경음악 두 곡(구간마다 번갈아)
SEQ, offs, seg, t = [], {}, [0.0], 0.0
for ch in CHS:
    if ch != '오프닝':
        SEQ.append(f'{OUT}/card_{ch}.mp4'); seg.append(t); t += dur(SEQ[-1])
    SEQ.append(f'{OUT}/{ch}.mp4'); offs[ch] = t; t += dur(SEQ[-1])
TOTAL = t; seg.append(TOTAL)


def ts(x):
    x = max(0, x); return f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'


cues = []
for ch in CHS:
    cues += [(offs[ch] + a, offs[ch] + b, s) for a, b, s in json.load(open(f'{OUT}/{ch}_cues.json'))['cues']]

ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "WrapStyle: 2", "", "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, "
       "StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Sub,Noto Sans KR,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,3.5,1.5,2,80,80,70,1",
       "Style: Note,Noto Sans KR,30,&H00DDDDDD,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,2,0,7,60,60,40,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for a, b, s in cues:
    s = s.replace('"', '').rstrip('.,')
    ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,{{\\fad(80,80)}}{s}")
ass.append(f"Dialogue: 0,{ts(1.0)},{ts(9.0)},Note,,0,0,0,,{{\\fad(300,300)}}※ 공개 자료와 매물 시세를 바탕으로 재구성한 이야기입니다. 매장마다 수익은 다릅니다")
open(f'{OUT}/subs.ass', 'w').write('\n'.join(ass) + '\n')
with open(f'{OUT}/subs.srt', 'w') as f:
    for n, (a, b, s) in enumerate(cues, 1):
        s = s.replace('"', '').rstrip('.,')
        f.write(f"{n}\n{ts(a).replace('.', ',')}0 --> {ts(b).replace('.', ',')}0\n{s}\n\n")
# 영상 이어 붙이기 + 자막
lst = f'{OUT}/seq.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in SEQ))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', f"ass={OUT}/subs.ass:fontsdir={F}",
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le',
                f'{OUT}/joined.mkv'], check=True)
# 배경음악: 구간(오프닝, 카드+장)마다 A/B 번갈아, 1.5초 겹침, 나레이션 때 자동으로 줄임
XF = 1.5; ins, flt = [], []
for i in range(len(seg) - 1):
    s = max(0.0, seg[i] - (XF / 2 if i else 0)); e = min(TOTAL, seg[i + 1] + XF / 2); L = e - s
    last = i == len(seg) - 2; fo = 3 if last else XF
    ins += ['-stream_loop', '-1', '-i', BGM[i % 2]]
    flt.append(f'[{i}]atrim=0:{L:.3f},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,afade=t=in:d={XF if i else 0.01},'
               f'afade=t=out:st={L - fo:.3f}:d={fo},adelay={int(s * 1000)}|{int(s * 1000)}[m{i}]')
n = len(seg) - 1
ins += ['-i', f'{OUT}/joined.mkv']
flt.append(''.join(f'[m{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0,volume=0.55,atrim=0:{TOTAL:.3f}[bed]')
flt.append(f'[{n}:a]aformat=channel_layouts=stereo,asplit=2[v1][v2]')
flt.append('[bed][v1]sidechaincompress=threshold=0.02:ratio=6:attack=80:release=900:makeup=1[duck]')
flt.append('[v2][duck]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(flt), '-map', f'{n}:v', '-map', '[a]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{OUT}/full.mp4'], check=True)
print('done', round(TOTAL, 1), json.dumps({c: round(o, 1) for c, o in offs.items()}, ensure_ascii=False))
