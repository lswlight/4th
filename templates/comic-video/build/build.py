"""장별 영상: python3 build.py 오프닝 1장 ... → out/<장>.mp4 + out/<장>_cues.json"""
import json, os, re, subprocess, sys
from common import *
from spec import SHOTS, PANELS
D = os.path.dirname(os.path.abspath(__file__))
OUT = f'{D}/out'; TMP = f'{D}/tmp'
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
XF = 0.5
_pc = {}


def piece(i):
    if i not in _pc: _pc[i] = Piece(i)
    return _pc[i]


def lufs(p):
    out = subprocess.run(['ffmpeg', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', out)[-1])


def layout(ch):
    ks = [i for i, p in enumerate(P) if p['ch'] == ch and not p.get('skip')]
    start, t = {}, LEAD
    for k in ks:
        start[k] = t; t += piece(k).d + GAP
    return ks, start, t - GAP + TAIL


def shot_clip(path, out, n, z0, z1, cx, cy):
    z = f"{z0}+({z1}-{z0})*on/{n}"
    vf = (f"scale=2880:1620:flags=lanczos,"
          f"zoompan=z='{z}':x='(iw-iw/zoom)*{cx}':y='(ih-ih/zoom)*{cy}':d={n}:s={W}x{H}:fps={FPS},"
          f"eq=saturation=0.95:contrast=1.03,vignette=PI/5,format=yuv420p")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', path, '-vf', vf, '-frames:v', str(n),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out], check=True)


def build(ch):
    ks, start, total = layout(ch)
    T = lambda k, f=None: start[k] + (piece(k).find(f) if f else piece(k).segs[0][0])
    E = lambda k: start[k] + piece(k).segs[-1][1] + 0.5
    # 소리
    inp, fc = [], []
    for j, k in enumerate(ks):
        ms = int(start[k] * 1000); inp += ['-i', AUD[k]]
        fc.append(f'[{j}]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{j}]')
    fc.append(''.join(f'[a{j}]' for j in range(len(ks))) + f'amix=inputs={len(ks)}:normalize=0,apad[a]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *inp, '-filter_complex', ';'.join(fc), '-map', '[a]', '-t', f'{total:.3f}',
                    '-ar', '44100', f'{TMP}/{ch}_audio.wav'], check=True)
    # 컷
    sh = []
    for s in (s for s in SHOTS if s[0] in ks):  # 같은 그림이 이어지면 겹쳐 보이지 않게 한 컷으로 이어서 천천히 당긴다 (5탄 42번)
        if sh and sh[-1][2] == s[2]: sh[-1] = sh[-1][:4] + (s[4],) + sh[-1][5:]
        else: sh.append(s)
    times = [0.0 if j == 0 else T(s[0], s[1]) - 0.25 for j, s in enumerate(sh)] + [total]
    clips = []
    for j, (k, f, img, z0, z1, cx, cy) in enumerate(sh):
        a, b = times[j], times[j + 1]
        L = (b - a) + (XF if j < len(sh) - 1 else 0)
        n = int(round(L * FPS)); p = f'{TMP}/{ch}_s{j:02d}.mp4'
        shot_clip(f'{IMG}/{img}.png', p, n, z0, z1, cx, cy); clips.append((p, n / FPS))
    vin, vfc, last, off = [], [], '0:v', 0.0
    for p, _ in clips: vin += ['-i', p]
    for j in range(1, len(clips)):
        off += clips[j - 1][1] - XF
        vfc.append(f'[{last}][{j}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{j}]'); last = f'x{j}'
    vfc.append(f'[{last}]format=yuv420p[vb]')
    # 패널
    pn = [p for p in PANELS if p[0] in ks]
    pidx = len(clips)
    if pn:
        pin, pfc, pl = [], [f'color=c=black@0.0:s={W}x{H}:r={FPS}:d={total:.3f},format=rgba[c]'], 'c'
        for j, (k, f, end, pos, title, rows) in enumerate(pn):
            a = T(k, f) - 0.1
            b = E(end) if isinstance(end, int) else T(*end) - 0.15
            if j + 1 < len(pn):
                k2, f2 = pn[j + 1][:2]; b = min(b, T(k2, f2) - 0.1) if T(k2, f2) - 0.1 > a else b
            b = min(b, total - 0.6)
            png = panel_png(f'{TMP}/{ch}_p{j:02d}.png', rows, pos, None if title == 'big' else title, big=(title == 'big'))
            pin += ['-i', png]
            pfc.append(f"[{j}:v]format=rgba,loop=-1:size=1:start=0,setpts=N/{FPS}/TB,trim=0:{total:.3f}[i{j}]")
            pfc.append(f"[{pl}][i{j}]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[q{j}]"); pl = f'q{j}'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', *pin, '-filter_complex', ';'.join(pfc), '-map', f'[{pl}]',
                        '-c:v', 'qtrle', '-t', f'{total:.3f}', f'{TMP}/{ch}_panels.mov'], check=True)
        vin += ['-i', f'{TMP}/{ch}_panels.mov']
        vfc.append(f'[vb][{pidx}:v]overlay=0:0[vo]'); last = 'vo'; aidx = pidx + 1
    else:
        last = 'vb'; aidx = pidx
    vin += ['-i', f'{TMP}/{ch}_audio.wav']
    vfc.append(f'[{last}]fade=in:st=0:d=0.5,fade=out:st={total - 0.8:.3f}:d=0.8[v]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *vin, '-filter_complex', ';'.join(vfc), '-map', '[v]', '-map', f'{aidx}:a',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                    '-t', f'{total:.3f}', '-movflags', '+faststart', f'{OUT}/{ch}.mp4'], check=True)
    cues = []
    for k in ks:
        cues += [(start[k] + a, start[k] + b, t) for a, b, t in piece(k).cues()]
    json.dump({'total': total, 'cues': cues}, open(f'{OUT}/{ch}_cues.json', 'w'), ensure_ascii=False)
    print('done', ch, round(total, 1), flush=True)


if __name__ == '__main__':
    for ch in sys.argv[1:] or CHS:
        build(ch)
