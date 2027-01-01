#!/usr/bin/env bash
# 기본 도구 설치 (무료): ffmpeg 확인, 파이썬 패키지, 한글 글꼴(Noto Sans KR, 도현체)
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"
command -v ffmpeg >/dev/null || { echo "ffmpeg 가 없습니다. 리눅스: sudo apt-get install ffmpeg, 맥: brew install ffmpeg"; exit 1; }
python3 -m pip install -q -r "$H/requirements-core.txt"
F="$H/../../templates/slide-video/get_fonts.sh"
if [ -f "$F" ]; then bash "$F" >/dev/null && echo "글꼴: ~/.cache/slide-video/fonts"; else echo "4번 저장소 전체를 받아야 글꼴 스크립트가 있습니다"; fi
command -v node >/dev/null || echo "참고: Node 가 없습니다. HyperFrames, bang-motion, shotcraft 에 필요합니다(https://nodejs.org)."
echo "기본 도구 준비 끝"
