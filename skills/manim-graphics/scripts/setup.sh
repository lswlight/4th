#!/usr/bin/env bash
# manim 설치(처음 한 번, 20초쯤). 이미 있으면 바로 끝난다. 사용: bash setup.sh
set -e
V="${MANIM_VENV:-$HOME/.cache/manim-venv}"; F="${SV_FONTS:-$HOME/.cache/slide-video/fonts}"
if ! "$V/bin/python" -W ignore -c 'import manim' 2>/dev/null; then
  if ! pkg-config --exists 'pangocairo >= 1.30' 2>/dev/null; then
    P="libpango1.0-dev libcairo2-dev pkg-config"
    if command -v apt-get >/dev/null; then S=; [ "$(id -u)" = 0 ] || S=sudo; $S apt-get install -y -q $P >/dev/null 2>&1 || { $S apt-get update -q >/dev/null; $S apt-get install -y -q $P >/dev/null; }
    else echo "Pango·Cairo 를 먼저 설치하세요 (맥: brew install pango cairo pkg-config)"; exit 1; fi
  fi
  python3 -m venv "$V"; "$V/bin/pip" install -q --disable-pip-version-check 'manim==0.22.1'
fi
mkdir -p "$F"; CSS=
for w in 500 700 900; do [ -s "$F/NotoSansKR-$w.ttf" ] && continue
  [ -n "$CSS" ] || CSS=$(curl -fsS -A "Wget/1.21" "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;900")
  U=$(echo "$CSS" | grep -A4 "font-weight: $w" | grep -o 'https://[^)]*\.ttf' | head -1); curl -fsS -o "$F/NotoSansKR-$w.ttf" "$U"; done
command -v ffmpeg >/dev/null || echo "주의: ffmpeg 가 없다. 소리 합치기와 점검 사진에 필요하다."
echo "준비됨: $("$V/bin/manim" --version | head -1)"
