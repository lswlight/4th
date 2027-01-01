#!/usr/bin/env bash
# 무거운 도구 설치 (무료, 몇 GB). 입 모양과 오려내기용. 사용: bash install_ai.sh [가상환경 자리, 기본 ~/.irados-ai]
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; V="${1:-$HOME/.irados-ai}"
[ -x "$V/bin/python" ] || python3 -m venv "$V"
"$V/bin/pip" install -q -r "$H/requirements-ai.txt"
echo "준비 끝: $V"
echo "다음: guides/02 의 '입 모양 맞추기' 준비(LatentSync 코드와 모델 받기)를 따라 합니다."
echo "목소리 복제는 따로: bash <1번 저장소>/skills/my-voice/scripts/setup.sh (디스크 약 13GB)"
