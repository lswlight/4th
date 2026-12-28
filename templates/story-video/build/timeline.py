"""10탄 전체 시간표 → build/timeline.json
- 장 순서대로: (오프닝 제외) 장 카드 3초 → 장 앞 LEAD → 줄 + GAP … → TAIL
- 화면: prompts/cuts_v5.md 대응표 189개 + 8초 넘는 줄 나누기(248 → 117b, 287 → K13b)
- G01: 줄 22 뒤 나레이션 없는 4.0초(1년 패널, cuts_v5 '그래픽 단계')"""
import json, re, difflib, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D)
C = json.load(open(f'{D}/clips.json'))
CARD, LEAD, GAP, TAIL = 3.0, 0.5, 0.5, 1.2
AFTER = {22: 4.0}  # 줄 뒤 나레이션 없는 시간
norm = lambda s: re.sub(r'[^0-9A-Za-z가-힣]', '', s)


def char_times(c):
    t = c['text']; idx = [k for k, ch in enumerate(t) if re.match(r'[0-9A-Za-z가-힣]', ch)]
    sc = ''.join(t[k] for k in idx)
    wc, wst, prev = '', [], 0.0
    for a, b, w in c['words']:
        s = max(a, prev); n = norm(w)
        for q in range(len(n)): wst.append(s + (b - s) * q / max(1, len(n)))
        wc += n; prev = b
    sm = difflib.SequenceMatcher(None, sc, wc, autojunk=False); m = {}
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): m[blk.a + k] = wst[blk.b + k]
    out = [None] * (len(t) + 1)
    for j, k in enumerate(idx):
        if j in m: out[k] = m[j]
    last = 0.0
    for k in range(len(t)):
        if out[k] is None: out[k] = last
        last = out[k]
    out[len(t)] = c['dur']
    for k in range(1, len(out)): out[k] = max(out[k], out[k - 1])
    return out


secs = []
for i, c in enumerate(C):
    if not secs or secs[-1]['ch'] != c['ch']: secs.append({'ch': c['ch'], 'lines': []})
    secs[-1]['lines'].append(i)
t = 0.0
for s in secs:
    name = s['ch'].split('.')[0]; s['name'] = name
    s['title'] = s['ch'].split('.', 1)[1].strip() if '.' in s['ch'] else ''
    if name != '오프닝': s['card'] = [t, t + CARD]; t += CARD
    s['start'] = t; t += LEAD
    for k, i in enumerate(s['lines']):
        C[i]['t0'] = t; C[i]['ct'] = [t + x for x in char_times(C[i])]
        t += C[i]['dur'] + AFTER.get(C[i]['no'], 0) + (GAP if k < len(s['lines']) - 1 else 0)
    t += TAIL; s['end'] = t
TOTAL = t
byno = {c['no']: i for i, c in enumerate(C)}
md = open(f'{R}/prompts/cuts_v5.md', encoding='utf-8').read()
rows = re.findall(r'^\| (\d+) \| ([\d,]+) \| (.*) \| (\S+) \| (그림|그래픽) \| ([\d.]+) \|$', md, re.M)
assert len(rows) == 189, len(rows)
SPLIT = {248: ('도 있었고,', '117b'), 287: ('취소했습니다.', 'K13b')}
screens = []
for scr, lines, text, img, kind, _ in rows:
    nos = [int(x) for x in lines.split(',')]; i0 = byno[nos[0]]
    screens.append({'scr': scr, 'img': img, 'kind': kind, 'lines': nos, 'start': C[i0]['t0'] - 0.25})
    if len(nos) == 1 and nos[0] in SPLIT:
        sub, img2 = SPLIT[nos[0]]; c = C[byno[nos[0]]]
        k = c['text'].find(sub); assert k >= 0, sub; k += len(sub)
        while c['text'][k] == ' ': k += 1
        a = c['ct'][k - len(sub) - 1]; b = c['ct'][k]   # 쉼 가운데에서 자름
        screens.append({'scr': scr + '-2', 'img': img2, 'kind': '그림', 'lines': nos, 'start': (a + b) / 2 if b - a < 1.2 else b - 0.2})
for s in secs:
    first = C[s['lines'][0]]['no']
    for sc in screens:
        if sc['lines'][0] == first: sc['start'] = s['start']
screens.sort(key=lambda x: x['start'])
for j, sc in enumerate(screens):
    sec = next(s for s in secs if s['start'] - 0.01 <= sc['start'] < s['end'])
    sc['sec'] = sec['name']
    nxt = screens[j + 1]['start'] if j + 1 < len(screens) else TOTAL
    sc['end'] = min(nxt, sec['end'])
json.dump({'total': TOTAL, 'sections': secs, 'lines': C, 'screens': screens}, open(f'{D}/timeline.json', 'w'), ensure_ascii=False)
d = [s['end'] - s['start'] for s in screens]
print(f'전체 {int(TOTAL//60)}분 {TOTAL%60:.1f}초, 화면 {len(screens)}개, 평균 {sum(d)/len(d):.2f}초, 가장 긴 {max(d):.1f}초')
for s in screens:
    L = s['end'] - s['start']
    if L > 10.0: print('10초 넘음', s['scr'], s['img'], s['kind'], round(L, 1))
