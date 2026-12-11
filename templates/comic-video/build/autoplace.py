"""패널 자리 자동 고르기: python3 autoplace.py → placement.json
faces.json(머리), signs.json(간판)을 보고 패널마다 얼굴·간판을 가장 덜 가리는 자리를 고른다.
같은 제목이 이어지는 패널 묶음은 한 자리로 두고, 그래도 가리면 컷이 바뀌는 곳에서만 자리를 옮긴다."""
import json, os, tempfile
from PIL import Image
from common import W, H, panel_png
from spec import SHOTS, _RAW as PANELS
D = os.path.dirname(os.path.abspath(__file__))
FACES = json.load(open(f'{D}/faces.json'))
SIGNS = json.load(open(f'{D}/signs.json')) if os.path.exists(f'{D}/signs.json') else {}  # 간판 상자(없어도 됨)
SMALL = ['right', 'left', 'rightlow', 'leftlow']
BIG = ['center', 'top', 'left', 'right', 'leftlow', 'rightlow']
TD = tempfile.mkdtemp()
_rc = {}


def end_line(e): return e[0] if isinstance(e, tuple) else e


def shots_in(s, e):
    before = [x for x in SHOTS if x[0] <= s]
    return ([before[-1]] if before else []) + [x for x in SHOTS if s < x[0] <= e]


def screen_boxes(shot):
    _, _, img, z0, z1, cx, cy = shot
    boxes = [b for b in FACES.get(img, []) if b[3] - b[1] >= 0.07] + SIGNS.get(img, [])
    out = []
    for z in (z0, z1):
        ox, oy = (1 - 1 / z) * cx, (1 - 1 / z) * cy
        for x0, y0, x1, y1 in boxes:
            out.append(((x0 - .02 - ox) * z * W, (y0 - .02 - oy) * z * H, (x1 + .02 - ox) * z * W, (y1 + .02 - oy) * z * H))
    return out


def rect(j, pos):
    if (j, pos) not in _rc:
        p = PANELS[j]; big = p[4] == 'big'
        _rc[j, pos] = Image.open(panel_png(f'{TD}/{j}_{pos}.png', p[5], pos, None if big else p[4], big=big)).getbbox()
    return _rc[j, pos]


def overlap(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))


def cost(j, pos, s=None, e=None):
    p = PANELS[j]; s = p[0] if s is None else s; e = end_line(p[2]) if e is None else e
    r = rect(j, pos)
    return sum(overlap(r, b) for sh in shots_in(s, e) for b in screen_boxes(sh)) / 1000


def segments(j):
    """패널이 떠 있는 동안 컷이 바뀌는 줄로 나눈 구간 [(시작, 끝), ...]"""
    s, e = PANELS[j][0], end_line(PANELS[j][2])
    cuts = [s] + [x[0] for x in SHOTS if s < x[0] <= e]
    return [(a, (cuts[i + 1] - 1) if i + 1 < len(cuts) else e) for i, a in enumerate(cuts)]


# 묶음: 같은 제목이 연달아 오는 패널
groups, cur = [], []
for j, p in enumerate(PANELS):
    if p[4] == 'big' or p[3] == 'center':
        if cur: groups.append(cur); cur = []
        groups.append([j]); continue
    if cur and p[4] is not None and PANELS[cur[-1]][4] == p[4]: cur.append(j)
    else:
        if cur: groups.append(cur)
        cur = [j]
if cur: groups.append(cur)

plan = {}
for g in groups:
    p0 = PANELS[g[0]]; old = p0[3]
    cands = BIG if (p0[4] == 'big' or old == 'center') else SMALL
    sc = {q: sum(cost(j, q) for j in g) for q in cands}
    best = min(cands, key=lambda q: (round(sc[q]), q != old))
    for j in g: plan[j] = [[PANELS[j][0], best]]
    note = ''
    if round(sc[best]) > 0 and cands is SMALL:  # 한 자리로 못 피하면 컷마다 자리 고르기 (앞 자리를 되도록 유지)
        prev, tot, trial = best, 0, {}
        for j in g:
            segs = []
            for a, b in segments(j):
                q = min(cands, key=lambda q: (round(cost(j, q, a, b) / 20), q != prev))
                tot += cost(j, q, a, b)
                if not segs or segs[-1][1] != q: segs.append([a, q])
                prev = q
            trial[j] = segs
        if tot < sc[best] * 0.6:
            plan.update(trial); note = f'  컷마다 옮김 → 겹침 {tot:.0f}: ' + ' '.join(f'{a}:{q}' for j in g for a, q in trial[j])
    tag = '' if best == old else f' → {best}'
    left = '' if round(sc[best]) == 0 else f'  (겹침 {sc[best]:.0f})'
    print(f'줄 {p0[0]:3d}~{end_line(PANELS[g[-1]][2]):3d} {old:8s}{tag:12s}{left}{note}')

json.dump({str(j): v for j, v in plan.items()}, open(f'{D}/placement.json', 'w'), ensure_ascii=False, indent=0)
print('placement.json 저장')
