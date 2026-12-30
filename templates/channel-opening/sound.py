"""채널 오프닝 소리(직접 합성). 사용법: python3 sound.py 결과.wav   (numpy 필요)"""
import sys, wave, numpy as np
SR, DUR = 48000, 5.0
HIT = [.35 + .45 * i for i in range(5)]; LAND = 3.02          # index.html 과 같은 시각
N = int(SR * DUR); mix = np.zeros((N, 2)); rng = np.random.default_rng(3)
def put(t, s, vol, pan=0.):
    i = int(t * SR); s = s[:N - i]; mix[i:i + len(s)] += np.stack([s * (1 - max(0, pan)), s * (1 + min(0, pan))], 1) * vol
def T(d): return np.arange(int(SR * d)) / SR
def bell(f, d=1.4):                                             # 금화·마림바 느낌
    t = T(d); return (np.sin(2*np.pi*f*t)*np.exp(-5*t) + .45*np.sin(2*np.pi*f*3.93*t)*np.exp(-16*t) + .25*np.sin(2*np.pi*f*2*t)*np.exp(-8*t)) * np.minimum(1, t/.002)
def thud(f=120):
    t = T(.35); return np.sin(2*np.pi*(f*t + 60*(1-np.exp(-22*t))/22)) * np.exp(-13*t) * np.minimum(1, t/.002)
def band(x, lo, hi):
    F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1/SR); F *= np.exp(-((np.log(np.maximum(q, 1)) - np.log((lo*hi)**.5)) / np.log((hi/lo)**.5))**2); return np.fft.irfft(F, len(x))
def whoosh(d, lo, hi, peak):
    t = T(d); n = band(rng.standard_normal(len(t)), lo, hi); n /= np.abs(n).max(); k = t/d; return n * np.where(k < peak, (k/peak)**2, ((1-k)/(1-peak))**1.6)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
for i, (t, m) in enumerate(zip(HIT, [72, 76, 79, 84, 88])):      # 도 미 솔 도 미
    p = -.5 + .25 * i; put(t, bell(hz(m)), .42, p); put(t, thud(105 + 8 * i), .55); put(t, whoosh(.24, 500, 2600, .3), .10, p)
put(2.28, whoosh(.95, 500, 5000, .72), .26)
for i in range(6): put(2.36 + i * .1, bell(hz(91 + [0, 2, 5, 7, 9, 12][i]), .5), .07, .5 - .2 * i)   # 빙글 도는 금화
put(LAND, thud(78), .95)
for m, p in [(60, 0), (67, -.3), (72, .3), (76, -.2), (79, .2), (84, 0)]: put(LAND, bell(hz(m), 1.95), .25, p)
t = T(DUR - LAND); pad = sum(np.sin(2*np.pi*hz(m)*t + .6*np.sin(2*np.pi*4.5*t)) for m in (48, 55, 60, 64)); put(LAND, pad * np.minimum(1, t/.05) * np.exp(-1.5*t), .075)
for i, m in enumerate([79, 84, 88]): put(LAND + .1 + i * .085, bell(hz(m), .9), .13, -.2 + .2 * i)  # 라·도·시
put(4.2, bell(hz(100), .7), .10, -.3)                             # 반짝
dry = mix.copy()
for d, v in [(.031, .16), (.057, .12), (.093, .09), (.139, .06)]:  # 짧은 울림
    k = int(d * SR); mix[k:] += dry[:-k, ::-1] * v
f = int(.25 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
mix = np.tanh(mix * 1.1); mix *= .8 / np.abs(mix).max()
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
