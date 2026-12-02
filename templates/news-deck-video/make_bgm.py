"""배경음(잔잔한 패드) 생성: python3 make_bgm.py [초, 기본 300] → bgm.m4a. 영상 쪽에서 반복·페이드하므로 길이는 대충이면 된다."""
import numpy as np, wave, subprocess, sys
T = float(sys.argv[1]) if len(sys.argv) > 1 else 300.0
sr = 44100; n = int(T * sr); t = np.arange(n) / sr; out = np.zeros(n)
ch = [[220, 261.63, 329.63], [174.61, 220, 261.63], [130.81, 196, 261.63, 329.63], [196, 246.94, 293.66]]  # Am F C G
L = 8.0
for k in range(int(T / L) + 2):
    st = k * L - 1.0; a = max(0, int(st * sr)); b = min(n, int((st + L + 2.5) * sr))
    if a >= b: continue
    tt = t[a:b] - st; env = np.clip(tt / 2.0, 0, 1) * np.clip((L + 2.5 - tt) / 2.5, 0, 1)
    for f in ch[k % 4]:
        for det in (1.0, 1.003, 0.997): out[a:b] += env * np.sin(2 * np.pi * f * det * tt + k) * 0.05
    out[a:b] += env * np.sin(2 * np.pi * ch[k % 4][0] / 2 * tt) * 0.08
d = int(0.11 * sr); rev = out.copy()
for i, g in enumerate([.5, .35, .25, .15]): rev[d * (i + 1):] += out[:-d * (i + 1)] * g
rev *= np.clip(t / 3, 0, 1) * np.clip((T - t) / 4, 0, 1); rev = rev / np.abs(rev).max() * 0.22
w = wave.open('bgm.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((rev * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'bgm.wav', '-af', 'lowpass=f=2500', '-c:a', 'aac', '-b:a', '128k', 'bgm.m4a'], check=True)
print(round(T, 1))
