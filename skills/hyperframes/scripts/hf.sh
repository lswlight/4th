#!/usr/bin/env bash
# HyperFrames 를 사용 기록 전송 없이 실행한다. 사용: bash hf.sh <명령> …   (프로젝트 폴더 안에서)
#   처음 한 번 ~/.cache/hyperframes-cli 에 설치한다(130MB쯤). 명령: init catalog add check snapshot render …
#   bash hf.sh local   프로젝트의 GSAP 주소를 파일로 바꾸고 한글 글꼴(NotoKR)을 넣는다. init·add 뒤에 매번 부른다
set -e
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 HYPERFRAMES_NO_UPDATE_CHECK=1
case "$1" in events|auth|share|publish|cloud|lambda|cloudrun|billing|usage|feedback|skills|upgrade|update|telemetry) echo "막아 둔 명령이다: $1 (외부 전송·계정·유료·자동 갱신)"; exit 1;; esac
D="${HF_DIR:-$HOME/.cache/hyperframes-cli}"; V=0.10.82
[ -f "$D/node_modules/gsap/dist/gsap.min.js" ] || { mkdir -p "$D"; (cd "$D"; [ -f package.json ] || echo '{"private":true}' > package.json; npm i --no-audit --no-fund --silent "hyperframes@$V" gsap@3.15.0); }
if [ -z "$HYPERFRAMES_BROWSER_PATH" ]; then for p in /opt/pw-browsers/chromium_headless_shell /opt/pw-browsers/chromium; do [ -f "$p" ] && export HYPERFRAMES_BROWSER_PATH=$p && break; done; fi
if [ "$1" = local ]; then
  [ -f index.html ] || { echo "프로젝트 폴더 안에서 부른다"; exit 1; }
  mkdir -p assets/js assets/fonts; F="${SV_FONTS:-$HOME/.cache/slide-video/fonts}"; mkdir -p "$F"; css=
  for w in 500 700 900; do if [ ! -s "$F/NotoSansKR-$w.ttf" ]; then [ -n "$css" ] || css=$(curl -fsS -A Wget/1.21 "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;900"); curl -fsS -o "$F/NotoSansKR-$w.ttf" "$(echo "$css" | grep -A4 "font-weight: $w" | grep -o 'https://[^)]*\.ttf' | head -1)"; fi; cp -f "$F/NotoSansKR-$w.ttf" assets/fonts/; done
  U='https://cdn\.jsdelivr\.net/npm/gsap@[0-9.]*/(dist/)?'
  find . -name '*.html' -not -path './.hyperframes/*' | while read -r f; do for j in $(grep -oE "$U[A-Za-z]+(\.min)?\.js" "$f" | sed 's#.*/##' | sort -u); do cp -f "$D/node_modules/gsap/dist/$j" assets/js/; done; sed -i -E "s#$U#assets/js/#g" "$f"; done
  R=$(grep -rlE 'https?://(cdn|unpkg)' --include=*.html . | grep -v '^./.hyperframes' || true); [ -z "$R" ] || echo "아직 외부 주소를 쓰는 파일: $R"
  echo "글꼴: @font-face{font-family:'NotoKR';font-weight:700;src:url('assets/fonts/NotoSansKR-700.ttf')} (500·700·900)"; exit; fi
exec "$D/node_modules/.bin/hyperframes" "$@"
