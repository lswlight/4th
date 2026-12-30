#!/usr/bin/env bash
# 음악 박자 찾기. 사용: bash beats.sh 음악파일 결과.json [--bpm 86] [--fps 30]   (처음 한 번 librosa 를 설치한다)
set -e
V="${BEATS_VENV:-$HOME/.cache/beats-venv}"
"$V/bin/python" -c 'import librosa' 2>/dev/null || { python3 -m venv "$V"; "$V/bin/pip" install -q --disable-pip-version-check 'librosa==1.1.0' soundfile; }
exec "$V/bin/python" -W ignore "$(dirname "$(realpath "$0")")/beats.py" "$@"
