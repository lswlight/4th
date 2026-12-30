#!/usr/bin/env bash
# 사용: bash render.sh 장면.py 클래스이름 결과.mp4 [wide|tall|alpha]
#   wide 1920x1080(기본) · tall 1080x1920(쇼츠) · alpha 배경 투명(결과는 .mov, 그림 위에 얹을 때)
# 끝나면 결과 옆에 <결과>_점검.jpg 를 만든다. 반드시 열어 본다. FPS=30 이 기본.
set -e
[ $# -ge 3 ] || { sed -n 2,4p "$0"; exit 1; }
HERE=$(cd "$(dirname "$0")" && pwd); V="${MANIM_VENV:-$HOME/.cache/manim-venv}"; bash "$HERE/setup.sh" >&2
IN=$(realpath "$1"); OUT=$(realpath -m "$3"); mkdir -p "$(dirname "$OUT")"; W=$(mktemp -d); trap 'rm -rf "${W:?}"' EXIT
A=(-r 1920,1080); case "${4:-wide}" in tall) A=(-r 1080,1920); export KR_TALL=1;; alpha) A+=(-t --format mov);; esac
export PYTHONPATH="$HERE:$PYTHONPATH"
"$V/bin/manim" "${A[@]}" --fps "${FPS:-30}" --media_dir "$W" --disable_caching --progress_bar none -v WARNING "$IN" "$2" >&2
R=$(find "$W/videos" -path '*partial*' -prune -o -type f \( -name '*.mp4' -o -name '*.mov' \) -print | head -1); cp "$R" "$OUT"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
ffmpeg -y -loglevel error -i "$OUT" -vf "fps=9/$D,scale=640:-2,tile=3x3" -frames:v 1 "${OUT%.*}_점검.jpg"
echo "$OUT ${D}초"
