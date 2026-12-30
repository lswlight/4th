#!/usr/bin/env bash
# 도트 이펙트 → 배경 투명 영상(.mov)
#   bash fx.sh list 낱말            이펙트 찾기(영어: coin, confetti, rain …)
#   bash fx.sh 분류/이름 결과.mov [배율=6] ['{"palette":[...]}'] [반복=1]
# 원본은 처음 쓸 때 ~/.cache/pixelfx 로 받는다. 결과 옆의 <결과>_점검.png 를 꼭 열어 본다.
set -e
C=5294518; D="${PIXELFX_DIR:-$HOME/.cache/pixelfx}"
if [ ! -f "$D/tools/render.mjs" ]; then mkdir -p "$D"; git -C "$D" init -q; git -C "$D" remote add origin https://github.com/patch-gg/pixelfx 2>/dev/null || true
  git -C "$D" fetch -q --depth 1 origin HEAD; git -C "$D" checkout -q FETCH_HEAD
  case "$(git -C "$D" rev-parse HEAD)" in $C*) ;; *) echo "참고: 시험한 판($C)보다 새 판이다. 결과를 더 꼼꼼히 본다." >&2;; esac; fi
[ "$1" = list ] && { shift; exec node "$D/tools/list.mjs" "$@"; }
[ $# -ge 2 ] || { sed -n 2,6p "$0"; exit 1; }
ID=$1; OUT=$(realpath -m "$2"); mkdir -p "$(dirname "$OUT")"; W=$(mktemp -d); trap 'rm -rf "${W:?}"' EXIT
A=("$ID" --sheet --no-actor --out "$W"); [ -n "$4" ] && A+=(--opts "$4"); node "$D/tools/render.mjs" "${A[@]}" >/dev/null
cp "$W/$ID/contact.png" "${OUT%.*}_점검.png"
python3 - "$W/$ID/$(basename "$ID")" "$OUT" "${3:-6}" "${5:-1}" <<'P'
import sys, json, subprocess
from PIL import Image
src, out, k, loops = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
j = json.load(open(src + '.json')); s = Image.open(src + '.png').convert('RGBA'); fr = j['frames']; fr = list(fr.values()) if isinstance(fr, dict) else fr
fps = j['meta']['pixelfx']['fps']; w, h = fr[0]['frame']['w'] * k, fr[0]['frame']['h'] * k
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{w}x{h}', '-r', str(fps), '-i', '-', '-c:v', 'qtrle', '-pix_fmt', 'argb', out], stdin=subprocess.PIPE)
for _ in range(loops):
    for f in fr:
        r = f['frame']; p.stdin.write(s.crop((r['x'], r['y'], r['x'] + r['w'], r['y'] + r['h'])).resize((w, h), Image.NEAREST).tobytes())
p.stdin.close(); sys.exit(p.wait()) if p.wait() else print(f'{out}  {w}x{h}  {fps}fps  {len(fr) * loops / fps:.1f}초')
P
