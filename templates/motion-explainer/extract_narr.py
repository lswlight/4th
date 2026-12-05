"""대본(md)에서 장면별 '▶ 음성' 원고를 뽑아 narr.json 으로 저장한다.
대본 형식: '**[장면 1-2] ...**' 줄 아래 어딘가에 '▶ 음성' 줄, 그 다음 줄부터 빈 줄 전까지가 원고.
사용: python3 extract_narr.py script.md  → narr.json (순서 = AI음성 파일 번호 sNN)"""
import json, re, sys
out = []; scene = None; lines = open(sys.argv[1], encoding='utf-8').read().splitlines(); i = 0
while i < len(lines):
    m = re.match(r'\*\*\[장면 ([0-9]+-[0-9]+)\]', lines[i])
    if m: scene = m.group(1)
    if lines[i].strip() == '▶ 음성' and scene:
        buf = []; i += 1
        while i < len(lines) and lines[i].strip(): buf.append(lines[i].strip()); i += 1
        out.append(dict(part=int(scene.split('-')[0]), scene=scene, text=' '.join(buf)))
    i += 1
json.dump(out, open('narr.json', 'w'), ensure_ascii=False, indent=1); print(len(out), 'scenes')
