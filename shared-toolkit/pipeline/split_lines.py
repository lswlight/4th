#!/usr/bin/env python3
"""긴 녹음 한 개를 원고 문장마다 잘라 파일로 나눈다. (무료, numpy만)

사용: python3 split_lines.py <녹음.wav> <원고.txt> <나올 폴더> [--start 1]
  원고.txt: 한 줄에 한 문장, 녹음에서 읽은 순서대로. 빈 줄과 '#' 줄은 건너뛴다.
  나오는 것: <나올 폴더>/001.wav, 002.wav ... 와 lines.json (번호, 글, 길이)
  --start: 첫 번호(기본 1). 여러 녹음을 이어서 번호를 매길 때 쓴다.

방법: 0.12초 넘게 조용한 곳을 문장 경계 후보로 잡고, 문장마다 한글 글자 수에 맞는 말 시간이 되도록
경계를 고른다. 문장 크기를 고르게 맞추고, 앞뒤를 살짝 부드럽게 줄인다.
자른 뒤 stt_check.py 로 받아쓰기해서 첫 낱말과 마지막 낱말이 맞는지 꼭 본다.
원본: 1번 저장소 episodes/공공기관이전_티어표/조립/전체/cut.py (편마다 적힌 경로, 번호를 뺐음)
"""
import json, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _wav

INF = 1e9


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    start = 1
    if "--start" in sys.argv:
        start = int(sys.argv[sys.argv.index("--start") + 1]); args.remove(str(start))
    if len(args) != 3:
        print(__doc__); sys.exit(2)
    rec, script, out = args
    tx = [l.strip() for l in open(script, encoding="utf-8") if l.strip() and not l.startswith("#")]
    x, sr = _wav.read(rec)
    H = sr // 100
    n = len(x) // H
    d = 20 * np.log10(np.sqrt((x[:n * H].reshape(n, H) ** 2).mean(1)) + 1e-7)
    q = d < -40
    g = []; i = 0
    while i < n:
        j = i
        while j < n and q[j]: j += 1
        if j - i >= 12: g.append((i, j))
        i = max(j, i + 1)
    s0 = g[0][1] if g and g[0][0] == 0 else 0
    e0 = g[-1][0] if g and g[-1][1] == n else n
    g = [a for a in g if a[0] > 0 and a[1] < n]
    silent = np.zeros(n, bool)
    for a, b in g: silent[a:b] = True
    voiced = np.cumsum(np.r_[0, ~silent])
    c = np.array([max(1, len(re.sub(r"[^가-힣A-Za-z0-9]", "", t))) for t in tx], float)
    ex = c / c.sum() * (voiced[e0] - voiced[s0])
    P = [(s0, s0)] + g + [(e0, e0)]
    K = len(tx)
    if len(P) - 1 < K:
        raise SystemExit(f"쉬는 곳이 {len(P) - 2}곳뿐이라 {K}문장으로 나눌 수 없습니다. 문장 사이를 조금 쉬어 다시 녹음하거나 원고를 나눠 주세요.")
    D = np.full((K + 1, len(P)), INF); BK = {}; D[0, 0] = 0
    for k in range(1, K + 1):
        for j in range(k, len(P)):
            if (k == K) != (j == len(P) - 1): continue
            for i in range(k - 1, j):
                if D[k - 1, i] >= INF: continue
                v = voiced[P[j][0]] - voiced[P[i][1]]
                co = D[k - 1, i] + ((v - ex[k - 1]) / (.10 * ex[k - 1] + 8)) ** 2 - (0 if k == K else 9 * min(1, (P[j][1] - P[j][0]) / 70))
                if co < D[k, j]: D[k, j] = co; BK[k, j] = i
    j = len(P) - 1; S = []
    for k in range(K, 0, -1):
        i = BK[k, j]; S.append((P[i][1], P[j][0])); j = i
    os.makedirs(out, exist_ok=True)
    info = {}
    for num, (t, (a, b)) in enumerate(zip(tx, S[::-1]), start):
        y = x[max(0, a * H - sr // 20):b * H + sr // 10].copy()
        f_in, f_out = sr // 100, sr // 25
        y[:f_in] *= np.linspace(0, 1, f_in); y[-f_out:] *= np.linspace(1, 0, f_out)
        F0 = y[:len(y) // H * H].reshape(-1, H); r = np.sqrt((F0 ** 2).mean(1))
        if (r > .02).any(): y *= .1 / np.sqrt((r[r > .02] ** 2).mean())
        name = f"{num:03d}"
        _wav.write(os.path.join(out, name + ".wav"), y, sr)
        info[name] = dict(text=t, dur=round(len(y) / sr, 3), peak=round(float(abs(y).max()), 3))
    json.dump(info, open(os.path.join(out, "lines.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(info)}문장, 모두 {sum(v['dur'] for v in info.values()):.1f}초 → {out}")


if __name__ == "__main__":
    main()
