"""타임라인·음성 트랙·자막(ASS) 만들기 → web/timeline.json, out/narr.wav, out/subs.ass
입력: web/spec.json(example_scenes.py 결과), stt.json(stt_all.py 결과), narr.json(extract_narr.py 결과), ai/sNN.mp3
- 장면 단계 시각: 큐 단어를 원고 글자에서 찾고, 받아쓰기 글자 시각에 difflib로 맞춰 정한다(받아쓰기 오타에 강하다).
- 자막: 원고 문장을 26자 안팎으로 나누고 NUM 표로 한글 숫자를 아라비아 숫자로 바꾼다. NUM 은 편마다 고친다.
- 자막 스타일: 이라도시 본편과 같은 Noto Sans KR 굵게 + 반투명 검정 박스."""
import json, re, subprocess, difflib, numpy as np, os
os.makedirs('out', exist_ok=True)
SP = json.load(open('web/spec.json')); ST = json.load(open('stt.json')); NR = json.load(open('narr.json'))
FPS = 30; SR = 48000; LEAD = 0.35; TAIL = 0.6

def dec(f):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(pcm, np.float32)

def norm(s): return re.sub(r'[\s.,?!·\-]', '', s.lower())

def align(i):
    st = ST[str(i)]; script = NR[i]['text']
    wc = ''; wt = []
    for w0, w1, wd in st['words']:
        s_ = norm(wd)
        for j, ch in enumerate(s_): wc += ch; wt.append(w0 + (w1 - w0) * (j + .5) / max(1, len(s_)))
    sc_norm = norm(script)
    sm = difflib.SequenceMatcher(None, sc_norm, wc, autojunk=False)
    mp = [None] * len(sc_norm)
    for a, b, n in sm.get_matching_blocks():
        for j in range(n): mp[a + j] = wt[b + j]
    known = [(k, v) for k, v in enumerate(mp) if v is not None]
    for k in range(len(mp)):
        if mp[k] is None:
            lo = max([q for q in known if q[0] < k], default=(0, 0.0), key=lambda q: q[0])
            hi = min([q for q in known if q[0] > k], default=(len(mp), st['dur']), key=lambda q: q[0])
            mp[k] = lo[1] + (hi[1] - lo[1]) * (k - lo[0]) / max(1, hi[0] - lo[0])
    return sc_norm, mp

def cue_time2(i, cue, after_idx):
    sn, mp = align(i)
    if isinstance(cue, (int, float)): return (cue * ST[str(i)]['dur'] if cue else 0.0), after_idx
    best = None
    for a in cue.split('|'):
        j = sn.find(norm(a), after_idx)
        if j >= 0 and (best is None or j < best): best = j
    if best is None: print('  !! cue miss', i, cue); return None, after_idx
    return max(0, mp[best] - 0.15), best + 1

TL = []; t = 0.0; audio_parts = []
for sc in SP:
    if sc['audio'] is None:
        dur = sc['dur']; steps = [0.0]
    else:
        st = ST[str(sc['audio'])]; ad = st['dur']
        tail = 5.5 if sc['id'] == '9-1' else TAIL
        dur = LEAD + ad + tail; steps = []; idx = 0
        for k, c in enumerate(sc['cues']):
            if k == 0: steps.append(0.0); continue
            ct, idx = cue_time2(sc['audio'], c, idx)
            if ct is None: ct = steps[-1] + 1.5 - LEAD
            ct = LEAD + ct
            ct = max(ct, steps[-1] + 0.7); steps.append(round(ct, 3))
        audio_parts.append((t + LEAD, f"ai/s{sc['audio']:02d}.mp3", sc['audio']))
    nf = round(dur * FPS); dur = nf / FPS
    TL.append(dict(id=sc['id'], start=round(t, 3), dur=dur, frames=nf, steps=steps))
    t += dur
TOTAL = t
json.dump(TL, open('web/timeline.json', 'w'), indent=0)
print('total', round(TOTAL, 1), 's =', int(TOTAL // 60), 'min', round(TOTAL % 60), 's')

# 음성 트랙
buf = np.zeros(int((TOTAL + 1) * SR), np.float32)
for st_, f, i in audio_parts:
    a = dec(f) * 10 ** (1.5 / 20); o = int(st_ * SR); buf[o:o + len(a)] += a
pcm = (np.clip(buf, -1, 1) * 32767).astype(np.int16)
import wave
with wave.open('out/narr.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# 자막: 원고 문장을 숫자 표기로 바꾸고, 받아쓰기 시각에 맞춘다
# 편마다 고친다: (원고 표기, 자막 표기). 긴 것부터 적는다.
NUM = [('이점오밀리그램', '2.5mg'), ('백오십만 원', '150만 원'), ('삼십만 원', '30만 원'), ('이천이십육 년', '2026년'),
       ('이십오 퍼센트', '25%'), ('천백 달러', '1,100달러'), ('세 배', '3배'), ('Mounjaro', '마운자로')]
def disp(s):
    for a, b in NUM: s = s.replace(a, b)
    return s

def chunks(text, maxc=26):
    out = []
    for sent in re.split(r'(?<=[.?!])\s+', text.strip()):
        words = sent.split(); L = len(sent)
        n = max(1, -(-L // maxc)); target = L / n; cur = ''
        for w in words:
            if cur and len(cur) + 1 + len(w) > target * 1.12 and len(out) < 10**6:
                out.append(cur); cur = w
            else: cur = (cur + ' ' + w).strip()
        if cur:
            if out and len(cur) <= 4 and not out[-1].endswith(('.', '?', '!')): out[-1] += ' ' + cur
            else: out.append(cur)
    return out

def tsfmt(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h}:{m:02d}:{s:05.2f}'

ev = []
for sc, tl in zip(SP, TL):
    if sc['audio'] is None: continue
    st = ST[str(sc['audio'])]; script = NR[sc['audio']]['text']
    sc_norm, mp = align(sc['audio'])
    pos = 0; base = tl['start'] + LEAD; cs = chunks(script)
    for ci, c in enumerate(cs):
        n = len(norm(c)); a = mp[min(pos, len(mp) - 1)]; b = mp[min(pos + n - 1, len(mp) - 1)]; pos += n
        ev.append([base + a - 0.08, base + b + 0.25, disp(c)])
# 겹침 정리
for i in range(len(ev) - 1):
    if ev[i][1] > ev[i + 1][0] - 0.02: ev[i][1] = ev[i + 1][0] - 0.02
    if ev[i][1] - ev[i][0] < 0.5: ev[i][1] = ev[i][0] + 0.5
head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Noto Sans KR,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H9A000000,1,0,0,0,100,100,0,0,3,14,0,2,140,140,24,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
with open('out/subs.ass', 'w') as f:
    f.write(head)
    for a, b, tx in ev:
        tx = tx.rstrip('.').replace(',', ',')
        f.write(f'Dialogue: 0,{tsfmt(a)},{tsfmt(b)},S,,0,0,0,,{tx}\n')
print('subs', len(ev))
