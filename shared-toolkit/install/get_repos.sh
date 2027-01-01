#!/usr/bin/env bash
# 1번, 4번 저장소 받기 (공개 저장소, 로그인 없이). 사용: bash get_repos.sh [받을 폴더, 기본 ~/irados]
set -euo pipefail
D="${1:-$HOME/irados}"; mkdir -p "$D"; cd "$D"
if [ -d 1st/.git ]; then git -C 1st pull -q --ff-only || true
else git clone -q --depth 1 https://github.com/lswlight/1st 1st; fi
if [ -d 4th/.git ]; then git -C 4th pull -q --ff-only || true
else git clone -q --depth 1 https://github.com/lswlight/4th 4th; fi
# 공용 도구 모음이 아직 main에 합쳐지지 않았으면 가지(branch)에서 받는다
if [ ! -d 4th/shared-toolkit ]; then
  git -C 4th fetch -q --depth 1 origin dongdong-toolkit && git -C 4th checkout -q -b dongdong-toolkit FETCH_HEAD
fi
echo "받음: $D/1st, $D/4th"
