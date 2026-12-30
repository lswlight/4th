#!/usr/bin/env bash
# 블렌더(화면 없이) 실행. 사용: bash run.sh 장면.py [still 프레임 결과.png | mp4 결과.mp4]
#   빠르게 보기: Q=low (640×360)   최종: Q=high (1920×1080)   기본: 1280×720   세로: TALL=1
# 처음 한 번 bpy 를 설치한다(1GB쯤).
set -e
V="${BLENDER_VENV:-$HOME/.cache/blender-venv}"; K="$(dirname "$(realpath "$0")")"
[ $# -ge 3 ] || { sed -n 2,4p "$0"; exit 1; }
if ! "$V/bin/python" -c 'import bpy' 2>/dev/null; then P=$(command -v python3.13) || { echo "파이썬 3.13 이 필요하다"; exit 1; }; "$P" -m venv "$V"; "$V/bin/pip" install -q --disable-pip-version-check 'bpy==5.3.1'; fi
F="${SV_FONTS:-$HOME/.cache/slide-video/fonts}"; mkdir -p "$F"
[ -s "$F/NotoSansKR-900.ttf" ] || curl -fsS -o "$F/NotoSansKR-900.ttf" "$(curl -fsS -A Wget/1.21 'https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@900' | grep -o 'https://[^)]*\.ttf' | head -1)"
export KFONT="$F/NotoSansKR-900.ttf"; SC=$(realpath "$1"); shift
PYTHONPATH="$K" "$V/bin/python" -W ignore "$SC" "$@" | grep -vE '^[0-9:.]+ +render|^Fra:|^ *$' || true
