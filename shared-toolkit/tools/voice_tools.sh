#!/usr/bin/env bash
# 나레이션 손질 도구 (무료: ffmpeg)
#   bash voice_tools.sh speed  원본.wav 결과.wav     민이 나레이션 1.1배 (목소리 높이는 그대로, 같은 녹음에 한 번만)
#   bash voice_tools.sh lip16k 원본.wav 결과.wav     입 모양 도구용 16kHz 한 채널
#   bash voice_tools.sh loud   파일                   소리 크기 재기 (목표 -14 LUFS, 최대 -1 dB)
#   bash voice_tools.sh len    파일                   길이(초)
set -euo pipefail
cmd="${1:-}"; a="${2:-}"; b="${3:-}"
case "$cmd" in
  speed)  ffmpeg -y -v error -i "$a" -af atempo=1.1 "$b" && echo "1.1배: $b ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$b")초)";;
  lip16k) ffmpeg -y -v error -i "$a" -ac 1 -ar 16000 -sample_fmt s16 "$b" && echo "16kHz: $b";;
  loud)   ffmpeg -hide_banner -nostats -i "$a" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | sed 's/^ */  /';;
  len)    ffprobe -v error -show_entries format=duration -of csv=p=0 "$a";;
  *) sed -n 2,6p "$0"; exit 2;;
esac
