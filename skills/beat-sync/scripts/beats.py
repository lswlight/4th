#!/usr/bin/env python3
"""음악 → 박자 시각. 사용: beats.py 음악파일 결과.json [--bpm 86] [--fps 30]
결과.json: bpm, beats(초), frames(프레임), strong(4박마다 센 박으로 보이는 시각)
결과_확인.wav: 음악 위에 박자마다 딱 소리를 얹은 것(귀로 확인용)"""
import argparse, json, numpy as np, librosa, soundfile as sf
a = argparse.ArgumentParser(); a.add_argument('src'); a.add_argument('out'); a.add_argument('--bpm', type=float); a.add_argument('--fps', type=float, default=30); a = a.parse_args()
y, sr = librosa.load(a.src, sr=22050); H = 128
# 촘촘한 눈금으로 소리가 튀는 순간을 재고, 박자를 가장 가까운 순간에 맞춘다
kw = dict(start_bpm=a.bpm, tightness=400) if a.bpm else {}
bpm, b = librosa.beat.beat_track(y=y, sr=sr, units='time', **kw)
if len(b) < 4: raise SystemExit('박자를 찾지 못했다. 박자가 뚜렷한 음악인지 확인한다.')
S = np.abs(librosa.stft(y, n_fft=512, hop_length=H, center=True)); E = np.log1p(20 * S).sum(0)
rise = np.maximum(0, np.diff(E, prepend=E[0])); ft = np.arange(len(rise)) * H / sr
def snap(t, w):
    i = np.where(abs(ft - t) <= w)[0]; j = i[rise[i].argmax()]; return ft[j], rise[j]
s = np.array([snap(t, .09) for t in b]); ok = s[:, 1] > np.percentile(rise, 90)
# 전체 어긋남을 바로잡고, 뚜렷한 소리가 있는 박만 그 순간에 붙인다
off = float(np.median((s[:, 0] - b)[ok])) if ok.any() else 0.
c = b + off; near = np.array([snap(t, .035) for t in np.maximum(c, 0)])
c = np.where(near[:, 1] > np.percentile(rise, 90), near[:, 0], c); c = c[(c >= 0) & (c < len(y) / sr)]
bpm = 60 / float(np.median(np.diff(c)))
low = S[:8].sum(0); lv = np.array([low[max(0, int(t * sr / H)):int(t * sr / H) + 12].mean() if int(t * sr / H) < len(low) else 0 for t in c])
ph = int(np.argmax([lv[i::4].mean() for i in range(4)]))
json.dump(dict(bpm=round(bpm, 1), fps=a.fps, beats=[round(float(t), 3) for t in c], frames=[round(float(t) * a.fps) for t in c], strong=[round(float(t), 3) for t in c[ph::4]]), open(a.out, 'w'), ensure_ascii=False)
k = librosa.clicks(times=c, sr=sr, length=len(y), click_freq=1500); sf.write(a.out.rsplit('.', 1)[0] + '_확인.wav', y * .6 + k * .4, sr)
g = np.diff(c); print(f'빠르기 {bpm:.1f}  박 {len(c)}개  첫 박 {c[0]:.2f}초  고르지 않은 간격 {int((abs(g - np.median(g)) > .06).sum())}곳  (다른 후보: {bpm/2:.0f}, {bpm*2/3:.0f}, {bpm*2:.0f})')
