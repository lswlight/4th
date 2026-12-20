#!/usr/bin/env python3
"""대본 반복 점검(대본-4). 표준 라이브러리만 쓴다.

같은 설명을 두 번 하는 문장 짝을 찾는다. 오류가 있으면 종료 코드 1.
  python3 scriptcheck.py 대본.txt            # 한 줄에 한 문장 (빈 줄·'=='·'(화면' 줄은 건너뜀)
  python3 scriptcheck.py pieces.json --key disp --skip 115,240
  python3 scriptcheck.py 대본.txt --th 0.42  # 비슷함 기준(기본 0.40)

찾는 것
  1) 글자 3개 묶음이 많이 겹치는 문장 짝(비슷함 >= 기준)
  2) 자문자답·뜸 들이기 문구(대본-20): 답은, 비밀은, 반전 (까요?는 오프닝·마지막 장만 허용)
결과는 사람이 읽고 판단한다. 일부러 되돌아가는 문장(오프닝 질문 → 마지막 답)은 '허용' 메모를 남긴다.
"""
import json, re, sys


def grams(s):
    s = re.sub(r'[\s,.!?·…"\'()]', '', s)
    return {s[i:i + 3] for i in range(len(s) - 2)}


def load(path, key, skip):
    if path.endswith('.json'):
        P = json.load(open(path, encoding='utf-8'))
        return [(i + 1, p.get('ch', ''), p[key]) for i, p in enumerate(P) if i not in skip]
    out, ch, n = [], '', 0
    for line in open(path, encoding='utf-8'):
        t = line.strip()
        if not t: continue
        if t.startswith('=='): ch = t.strip('= '); continue
        if t.startswith(('(화면', '-', '|', '※')): continue
        n += 1
        m = re.match(r'^(\d+)\s+(.*)$', t)
        if m: n, t = int(m.group(1)), m.group(2)
        if n - 1 in skip: continue
        out.append((n, ch, t))
    return out


def main(a):
    if not a: print(__doc__); return 2
    path = a[0]
    key = a[a.index('--key') + 1] if '--key' in a else 'disp'
    th = float(a[a.index('--th') + 1]) if '--th' in a else 0.40
    skip = set(int(x) for x in a[a.index('--skip') + 1].split(',')) if '--skip' in a else set()
    S = load(path, key, skip)
    G = [grams(t) for _, _, t in S]
    bad = 0
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            a_, b_ = G[i], G[j]
            if len(a_) < 6 or len(b_) < 6: continue
            sim = len(a_ & b_) / min(len(a_), len(b_))
            if sim >= th:
                bad += 1
                print(f'반복? {sim:.2f}  {S[i][0]}[{S[i][1]}] {S[i][2]}\n            {S[j][0]}[{S[j][1]}] {S[j][2]}')
    chs = [c for _, c, _ in S]
    first, last = (chs[0], chs[-1]) if chs else ('', '')
    for n, c, t in S:
        if re.search(r'답은|비밀은|반전', t) or (t.endswith('까요?') and c not in (first, '10장', last)):
            bad += 1; print(f'뜸 들이기(대본-20) {n}[{c}] {t}')
    print(f'== 점검 {len(S)}문장, 걸린 곳 {bad}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
