"""쇼츠 타임라인·음성·자막·엔딩 카드 → timeline.json, narr.wav, subs.ass, card.png"""
import json, re, subprocess, difflib, numpy as np, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SP = json.load(open('spec.json')); ST = json.load(open('stt.json'))
FPS = 30; SR = 48000; LEAD = 0.12; TAIL = 0.25; CARD = 4.5
TXT = ['같은 마운자로 한 달 치가, 미국에선 정가가 150만 원 가까이, 한국 약국에선 30만 원 정도입니다.',
       '그런데 일본 보험 약가로는, 5만 원도 안 됩니다.',
       '단, 이건 당뇨로 보험 처방을 받을 때 가격입니다. 살을 빼려고 자유진료로 사면, 값이 훨씬 올라갑니다.',
       '같은 회사, 같은 성분인데 왜 이럴까요? 답은 원가가 아니라, 누가 가격을 정하느냐에 있습니다.',
       '일본은 정부가 약가를 정하고, 미국은 정가 뒤에 보이지 않는 할인이 있고, 한국은 비급여라 회사 공급가가 가격의 바닥이 됩니다.',
       '그럼 한국 가격은 앞으로 내려갈까요? 숫자로 따져 본 본편에서 확인하세요.']
def norm(s): return re.sub(r'[\s.,?!·\-]', '', s.lower())
def align(i):
    st = ST[str(i)]; wc = ''; wt = []
    for w0, w1, wd in st['words']:
        s_ = norm(wd)
        for j, ch in enumerate(s_): wc += ch; wt.append(w0 + (w1 - w0) * (j + .5) / max(1, len(s_)))
    sn = norm(TXT[i]); mp = [None] * len(sn)
    for a, b, n in difflib.SequenceMatcher(None, sn, wc, autojunk=False).get_matching_blocks():
        for j in range(n): mp[a + j] = wt[b + j]
    kn = [(k, v) for k, v in enumerate(mp) if v is not None]
    for k in range(len(mp)):
        if mp[k] is None:
            lo = max([q for q in kn if q[0] < k], default=(0, 0.0), key=lambda q: q[0]); hi = min([q for q in kn if q[0] > k], default=(len(mp), st['dur']), key=lambda q: q[0])
            mp[k] = lo[1] + (hi[1] - lo[1]) * (k - lo[0]) / max(1, hi[0] - lo[0])
    return sn, mp
def dec(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
TL = []; t = 0.0; parts = []
for sc in SP:
    i = sc['audio']; a = dec(f'ai/v{i}.mp3'); end = max(w[1] for w in ST[str(i)]['words']) + 0.15
    a = a[:int(end * SR)]; dur = LEAD + len(a) / SR + TAIL; sn, mp = align(i); steps = [0.0]
    for c in sc['cues'][1:]:
        j = sn.find(norm(c)); steps.append(round(max(steps[-1] + 0.6, LEAD + mp[j] - 0.12), 3))
    nf = round(dur * FPS); dur = nf / FPS
    TL.append(dict(id=sc['id'], start=t, dur=dur, frames=nf, steps=steps)); parts.append((t + LEAD, a, i, sn, mp)); t += dur
TOT = t + CARD; json.dump(TL, open('timeline.json', 'w'))
buf = np.zeros(int((TOT + .5) * SR), np.float32)
for st_, a, *_ in parts: o = int(st_ * SR); buf[o:o + len(a)] += a * 10 ** (1.5 / 20)
with wave.open('narr.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(buf, -1, 1) * 32767).astype(np.int16).tobytes())
# 자막: 쉼표·마침표 단위, 13자 넘으면 두 줄
def ts(x): return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
ev = []
for (st_, a, i, sn, mp) in parts:
    pos = 0
    cs = [x.strip() for x in re.split(r'(?<=[,.?])\s+', TXT[i]) if x.strip()]
    for k in range(len(cs) - 2, -1, -1):
        if len(cs[k]) <= 3: cs[k] = cs[k] + ' ' + cs.pop(k + 1)
    for c in cs:
        n = len(norm(c)); s0 = st_ + mp[pos] - 0.08; s1 = st_ + mp[min(pos + n - 1, len(mp) - 1)] + 0.2; pos += n
        tx = c.rstrip('.,')
        if len(tx) > 13:
            ws = tx.replace('만 원', '만\u00a0원').split(' '); best = min(range(1, len(ws)), key=lambda k: abs(len(' '.join(ws[:k])) - len(tx) / 2)); tx = ' '.join(ws[:best]) + '\\N' + ' '.join(ws[best:])
        ev.append([s0, s1, tx.replace('\u00a0', ' ')])
for k in range(len(ev) - 1): ev[k][1] = min(ev[k][1], ev[k + 1][0] - 0.02)
ass = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', 'WrapStyle: 2', '', '[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       'Style: Sub,Noto Sans KR,62,&H00271811,&H00271811,&H00FFFFFF,&H00FFFFFF,1,0,0,0,100,100,0,0,3,18,0,8,60,60,1300,1', '', '[Events]',
       'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text'] + [f'Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,{x}' for a, b, x in ev]
open('subs.ass', 'w').write('\n'.join(ass) + '\n')
# 이라도시 쇼츠 엔딩 카드(다른 쇼츠와 같은 틀)
W, H = 1080, 1920; TTF = '../web/fonts'
DH = lambda s: ImageFont.truetype(f'{TTF}/DoHyeon-Regular.ttf', s); F = lambda w, s: ImageFont.truetype(f'{TTF}/NotoSansKR-{w}.ttf', s)
bg = Image.new('RGBA', (W, H), (246, 244, 239, 255)); d = ImageDraw.Draw(bg)
for x in range(0, W, 54): d.line((x, 0, x, H), fill=(232, 230, 225), width=1)
for y in range(0, H, 54): d.line((0, y, W, y), fill=(232, 230, 225), width=1)
d.rectangle((0, 0, W, 20), fill=(214, 40, 40)); INK = (22, 22, 22)
def ct(tx, y, f, col=INK): tw = d.textlength(tx, font=f); d.text(((W - tw) / 2, y), tx, font=f, fill=col)
ct('마운자로 6개국 가격 비교', 250, DH(100))
f = DH(110); tx = '본편에서 전부 공개'; tw = d.textlength(tx, font=f)
d.rectangle(((W - tw) / 2 - 8, 390 + 62, (W + tw) / 2 + 8, 390 + 118), fill=(255, 214, 10)); ct(tx, 390, f)
cd = Image.open('../web/img/irado_card.png').convert('RGBA'); cw = 900; cd = cd.resize((cw, int(cd.height * cw / cd.width)), Image.LANCZOS)
m = Image.new('L', cd.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cd.width - 1, cd.height - 1), 28, fill=255)
sh = Image.new('RGBA', (cd.width + 40, cd.height + 40), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 26, cd.width + 20, cd.height + 26), 28, fill=(0, 0, 0, 40))
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)), (70, 600)); bg.paste(cd, (90, 620), m)
d.rounded_rectangle((89, 619, 90 + cd.width, 620 + cd.height), 28, outline=(228, 224, 214), width=3)
f = F(900, 64); tx = '▶ 본편 보러 가기'; tw = d.textlength(tx, font=f); y0 = 620 + cd.height + 70
d.rounded_rectangle(((W - tw) / 2 - 60, y0, (W + tw) / 2 + 60, y0 + 130), 65, fill=(214, 40, 40)); d.text(((W - tw) / 2, y0 + 22), tx, font=f, fill=(255, 255, 255))
ct('한국 가격, 앞으로 어떻게 될까요?', y0 + 200, F(900, 44), (26, 154, 90))
ct('※ 협찬 아님 · 처방·용량은 반드시 의사와 상의', y0 + 280, F(700, 32), (110, 110, 110))
bg.convert('RGB').save('card.png')
print('total', round(TOT, 2), 'card at', round(t, 2)); [print(round(a, 2), round(b, 2), x) for a, b, x in ev]
