"""10탄: 줄마다 음성 잘라 다듬기 → build/clips/NNN.wav (48kHz 모노), build/clips.json
- 앞뒤 무음은 말소리 기준 앞 0.04초·뒤 0.10초만 남긴다.
- 줄 안의 무음이 0.9초보다 길면 0.6초로 줄인다.
- 재녹음 4문장은 파트 음량에 맞춘다(RMS).
- 낱말 시각(Whisper)은 다듬은 클립 기준으로 옮겨 적는다."""
import json, os, numpy as np, subprocess
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D)
SR = 48000
L = json.load(open(f'{D}/lines.json'))
os.makedirs(f'{D}/clips', exist_ok=True)
_pcm = {}


def pcm(p):
    if p not in _pcm:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{R}/{p}', '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout
        _pcm[p] = np.frombuffer(raw, np.float32)
    return _pcm[p]


WP = {}
for f in os.listdir(f'{R}/narr/stt'):
    if f[0].isdigit(): WP[f'narr/raw/{f[:-5]}.wav'] = json.load(open(f'{R}/narr/stt/{f}'))['words']
RW = {int(k): v for k, v in json.load(open(f'{R}/narr/stt/redo_words.json')).items()}
HOP = int(0.01 * SR)


def env(x):
    n = len(x) // HOP
    return 20 * np.log10(np.sqrt((x[:n * HOP].reshape(n, HOP) ** 2).mean(1)) + 1e-9)


def rms(x):
    e = env(x); m = e > -40; return 10 ** (e[m].mean() / 20) if m.any() else 1


ref = np.median([rms(pcm(l['src'])[int(l['start'] * SR):int(l['end'] * SR)]) for l in L if 'redo' not in l['src']][:60])
out, report = [], []
for i, l in enumerate(L):
    x = pcm(l['src'])[int(l['start'] * SR):int(l['end'] * SR)]
    if 'redo' in l['src']:
        g = ref / rms(x); x = x * g; report.append(f'줄 {l["seq"]:03d} 재녹음 음량 ×{g:.2f}')
    e = env(x); on = np.where(e > -42)[0]
    a = max(0, on[0] - 4); b = min(len(e), on[-1] + 10)
    seg = x[a * HOP:b * HOP]; base = l['start'] + a * HOP / SR
    e2 = env(seg); quiet = e2 < -42
    keep = np.ones(len(seg), bool); cuts = []
    k = 0
    while k < len(quiet):
        if quiet[k]:
            j = k
            while j < len(quiet) and quiet[j]: j += 1
            if (j - k) * 0.01 > 0.9:
                d0, d1 = k + 30, j - 30
                keep[d0 * HOP:d1 * HOP] = False; cuts.append((base + d0 * 0.01, (d1 - d0) * 0.01))
                report.append(f'줄 {l["seq"]:03d}: 줄 안 쉼 {(j-k)*0.01:.2f}초 → 0.6초')
            k = j
        else: k += 1
    seg = seg[keep]
    fn = f'build/clips/{i + 1:03d}.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', f'{R}/{fn}'],
                   input=(np.clip(seg, -1, 1) * 32767).astype('<i2').tobytes(), check=True)

    def rel(t):
        r = t - base
        for c0, dl in cuts:
            if t > c0 + dl: r -= dl
            elif t > c0: r -= (t - c0)
        return max(0.0, min(r, len(seg) / SR))
    W = RW[l['seq']] if 'redo' in l['src'] else WP[l['src']]
    ws = [[rel(w[0]), rel(w[1]), w[2].strip()] for w in W if l['start'] <= (w[0] + w[1]) / 2 < l['end'] and w[1] > w[0]]
    out.append({**{k2: l[k2] for k2 in ('no', 'ch', 'text', 'seq')}, 'file': fn, 'dur': len(seg) / SR, 'words': ws})
json.dump(out, open(f'{D}/clips.json', 'w'), ensure_ascii=False)
d = [o['dur'] for o in out]
print(len(out), '조각, 말 길이 합', round(sum(d), 1), '초, 가장 짧은', round(min(d), 2), '가장 긴', round(max(d), 2))
print('\n'.join(report))
