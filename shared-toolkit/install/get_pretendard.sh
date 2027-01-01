#!/usr/bin/env bash
# 채널 글꼴 Pretendard Black(v1.3.9, OFL-1.1, 무료)을 받아 ~/.cache/irados/fonts 에 둔다. npm 이 있어야 함.
# 사용: bash get_pretendard.sh
set -euo pipefail
D="$HOME/.cache/irados/fonts"; mkdir -p "$D"; T="$(mktemp -d)"; cd "$T"
npm pack pretendard@1.3.9 --silent >/dev/null && tar xzf pretendard-1.3.9.tgz
cp package/dist/public/static/alternative/Pretendard-Black.ttf package/dist/web/static/woff2/Pretendard-Black.woff2 "$D/"; cp package/dist/LICENSE.txt "$D/Pretendard-LICENSE.txt"
echo "0a7c1fd65a599f9d25de860cc832ea9ac40c207775e33eb4344a4647392a2b5d  $D/Pretendard-Black.ttf" | sha256sum -c -
rm -rf "$T"; echo "글꼴: $D/Pretendard-Black.ttf"
