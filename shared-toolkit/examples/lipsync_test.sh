#!/usr/bin/env bash
# 진짜 모델로 문장 하나를 시험한다. 사용: bash lipsync_test.sh <작업 자리> <사진.png> <문장.wav> [나올 이름, 기본 시험]
# 2초 녹음이면 CPU 4개에서 약 5~10분. 처음엔 1~2초짜리 짧은 문장으로 시험하세요.
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; P="$H/../pipeline"; W="$1"; IMG="$2"; WAV="$3"; N="${4:-시험}"; PY="$W/venv/bin/python"
B="${IMG%.*}"
"$PY" "$P/face_points.py" "$W/models/mediapipe/face_landmarker.task" "$IMG"
"$PY" "$P/lipsync_photo.py" --ls-src "$W/LatentSync" --unet "$W/models/latentsync-1.5/latentsync_unet.pt" \
  --vae "$W/models/sd-vae-ft-mse" --whisper "$W/models/whisper-tiny" "$IMG" "$B.npy" "$WAV" "$W/입/$N" --steps 10 --guidance 2.3
"$PY" "$P/lipsync_paste.py" "$IMG" "$W/입/$N" "$W/LatentSync" "$WAV" "$W/$N.mp4"
"$PY" "$H/lipsync_check.py" "$IMG" "$W/$N.mp4" "$W/입/$N"
echo "결과: $W/$N.mp4"
