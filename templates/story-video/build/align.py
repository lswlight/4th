"""10탄: 대본 나레이션 줄 ↔ 파트 음성(narr/raw 19개) → build/lines.json
경계: 앞 줄 마지막 낱말 끝 ~ 다음 줄 첫 낱말 시작 사이 가장 긴 무음의 가운데(조립-3).
재녹음 4문장(003·017·037·173)은 narr/redo 파일 전체를 쓴다."""
import json, re, subprocess, os
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D)
L = open(f'{R}/script_final.txt', encoding='utf-8').read().split('\n')
lines, ch = [], None
for no, s in enumerate(L, 1):
    if s.startswith('=='): ch = s.strip('= ').strip(); continue
    if not s.strip() or s.startswith('('): continue
    lines.append({'no': no, 'ch': ch, 'text': s.strip()})
cuts = {int(k): v for k, v in json.load(open(f'{R}/narr/cuts.json')).items()}
REDO = {3, 17, 37, 173}


def silences(p, noise=-38, d=0.10):
    log = subprocess.run(['ffmpeg', '-i', p, '-af', f'silencedetect=noise={noise}dB:d={d}', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    return list(zip([float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)],
                    [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]))


def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                        capture_output=True, text=True).stdout)


SIL, DUR, report = {}, {}, []
for n, l in enumerate(lines, 1):
    l['seq'] = n; c = cuts[n]; f = c['file']; l['src'] = f'narr/raw/{f}.wav'
    if f not in SIL: SIL[f] = silences(f'{R}/narr/raw/{f}.wav'); DUR[f] = dur(f'{R}/narr/raw/{f}.wav')
for n, l in enumerate(lines, 1):
    c = cuts[n]; f = c['file']
    # 시작
    if n > 1 and cuts[n - 1]['file'] == f:
        a, b = cuts[n - 1]['t1'] - 0.15, c['t0'] + 0.15
        cand = [(min(e, b + 0.3) - max(s, a - 0.3), s, e) for s, e in SIL[f] if s < b and e > a]
        if not cand:  # 낱말 시각이 맞붙으면 창을 넓힘
            a, b = a - 0.5, b + 0.5
            cand = [(min(e, b) - max(s, a), s, e) for s, e in SIL[f] if s < b and e > a and e - s > 0.2]
        if cand: _, s, e = max(cand); st = (s + e) / 2
        else: st = (cuts[n - 1]['t1'] + c['t0']) / 2; report.append(f'무음 못 찾음 {n - 1}→{n}')
        lines[n - 2]['end'] = st
    else: st = 0.0
    l['start'] = st
    if n == len(lines) or cuts[n + 1]['file'] != f: l['end'] = DUR[f]
for n, l in enumerate(lines, 1):
    if n in REDO: l['src'] = f'narr/redo/{n:03d}.wav'; l['start'] = 0.0; l['end'] = dur(f'{R}/{l["src"]}')
json.dump(lines, open(f'{D}/lines.json', 'w'), ensure_ascii=False, indent=0)
d = [l['end'] - l['start'] for l in lines]
print(len(lines), '줄, 가장 짧은', round(min(d), 2), '가장 긴', round(max(d), 2)); print('\n'.join(report))
