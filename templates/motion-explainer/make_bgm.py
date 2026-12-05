"""배경음악 직접 만들기(저작권 걱정 없는 잔잔한 패드 + 부드러운 아르페지오).
python3 make_bgm.py <길이초> <출력.wav>"""
import sys, wave, numpy as np
SR = 44100
dur = float(sys.argv[1]); out = sys.argv[2]
BPM = 80; beat = 60 / BPM; bar = beat * 4
# Cmaj7 - Am7 - Fmaj7 - G6 (조용하고 밝은 진행)
CH = [[48, 55, 59, 64], [45, 52, 55, 60], [41, 48, 52, 57], [43, 50, 52, 59]]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
n = int(dur * SR); t = np.arange(n) / SR
pad = np.zeros(n); arp = np.zeros(n); bass = np.zeros(n)
nb = int(np.ceil(dur / bar))
for b in range(nb):
    ch = CH[b % 4]; s0 = int(b * bar * SR); L = int(bar * SR * 1.15)
    seg = slice(s0, min(n, s0 + L)); tt = t[seg] - b * bar
    env = np.minimum(1, tt / 1.2) * np.minimum(1, np.maximum(0, (bar * 1.15 - tt) / 1.0))
    for m in ch:
        f = hz(m + 12)
        pad[seg] += env * (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.003 * tt) + 0.5 * np.sin(2 * np.pi * f * 0.997 * tt)) / 2
    bass[seg] += env * np.sin(2 * np.pi * hz(ch[0] - 12) * tt)
    # 8분음표 아르페지오
    notes = [ch[0] + 24, ch[1] + 24, ch[2] + 24, ch[3] + 24, ch[2] + 24, ch[1] + 24, ch[3] + 24, ch[1] + 24]
    for k, m in enumerate(notes):
        a0 = int((b * bar + k * beat / 2) * SR); a1 = min(n, a0 + int(SR * 1.2))
        if a0 >= n: break
        u = np.arange(a1 - a0) / SR; f = hz(m)
        arp[a0:a1] += np.exp(-u * 3.5) * (np.sin(2 * np.pi * f * u) + 0.3 * np.sin(2 * np.pi * 2 * f * u)) * (0.9 if k % 2 == 0 else 0.6)
mix = 0.35 * pad + 0.25 * arp + 0.3 * bass
# 아주 간단한 잔향(지연 몇 개)
for d, g in [(0.113, 0.3), (0.229, 0.22), (0.347, 0.15)]:
    k = int(d * SR); mix[k:] += g * mix[:-k]
fade = np.minimum(1, np.minimum(t / 3, (dur - t) / 4)); mix *= np.maximum(fade, 0)
mix /= np.abs(mix).max() * 1.12
pcm = (mix * 32767).astype(np.int16)
with wave.open(out, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('bgm', out, round(dur, 1))
