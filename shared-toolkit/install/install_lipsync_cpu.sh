#!/usr/bin/env bash
# 입 모양 맞추기 준비(무료). 가상환경 만들기 → 패키지 설치 → LatentSync 코드 받기 → 모델 받기.
# 사용: bash install_lipsync_cpu.sh [작업 자리, 기본 ~/irados-lipsync]
# 디스크: 패키지 약 3GB(CPU판 torch 기준), 모델 약 6GB. 메모리 16GB 권장.
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; W="${1:-$HOME/irados-lipsync}"; mkdir -p "$W"; cd "$W"
PY="${PYTHON:-python3.11}"; command -v "$PY" >/dev/null || PY=python3.10
[ -x venv/bin/python ] || "$PY" -m venv venv
venv/bin/pip install -q --upgrade pip
venv/bin/pip install -q torch==2.5.1 --index-url https://download.pytorch.org/whl/cpu
venv/bin/pip install -q -r "$H/requirements-lipsync-cpu.txt"
# LatentSync 코드 (Apache-2.0). 확인한 판: a229c39 (2025-06-20). 모델 구조는 1.5 와 같음.
[ -d LatentSync ] || git clone -q https://github.com/bytedance/LatentSync
git -C LatentSync checkout -q a229c3948406bc2cf6eaf4873e662e70c6a04746
D="venv/bin/huggingface-cli download"
# 1) 입 모양 모델: LatentSync 1.5 (1.6 아님). 5.07GB. 라이선스 openrail++
$D ByteDance/LatentSync-1.5 latentsync_unet.pt --local-dir models/latentsync-1.5
# 2) 그림 압축기(VAE): stabilityai/sd-vae-ft-mse, MIT, 335MB
$D stabilityai/sd-vae-ft-mse config.json diffusion_pytorch_model.safetensors --local-dir models/sd-vae-ft-mse
# 3) 소리 읽기: openai/whisper-tiny, Apache-2.0, 151MB (앞부분만 씀)
$D openai/whisper-tiny config.json model.safetensors preprocessor_config.json --local-dir models/whisper-tiny
# 4) 얼굴 점: MediaPipe Face Landmarker, Apache-2.0, 3.76MB (구글 공식 안내서가 알려 주는 곳)
$D litert-community/MediaPipe-FaceLandmarker face_landmarker.task --local-dir models/mediapipe
echo "64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff  models/mediapipe/face_landmarker.task" | sha256sum -c -
# 5) (선택) 배경 오려내기: BiRefNet portrait ONNX, MIT, 490MB
[ "${NO_CUTOUT:-0}" = 1 ] || $D onnx-community/BiRefNet-portrait-ONNX onnx/model_fp16.onnx --local-dir models/birefnet
echo "준비 끝: $W"
echo "시험: bash $H/../examples/lipsync_test.sh $W <사진.png> <문장.wav>"
