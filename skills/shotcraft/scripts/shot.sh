#!/usr/bin/env bash
# video-shotcraft 샷(Remotion) 하나를 골라 한글로 고쳐 영상으로 뽑는다.
#   bash shot.sh list [영어 낱말]           샷 찾기 (이름 · 길이 · 파일)
#   bash shot.sh new 샷이름 작업폴더        고칠 수 있게 복사 (글은 작업폴더/src/demos/…/*.tsx 에서 바꾼다)
#   bash shot.sh blank 작업폴더 [세로]      빈 틀: 그림 여러 장을 전환으로 잇는다 (src/Main.tsx 를 고친다)
#   bash shot.sh guide [낱말]               Remotion 공식 설명서 찾기 (낱말이 든 파일 경로)
#   bash shot.sh snap 작업폴더 20 60 140    그 프레임들을 한 장(_점검.jpg)으로
#   bash shot.sh mp4 작업폴더 결과.mp4      1920×1080 30fps
# 원본과 Remotion 은 처음 쓸 때 ~/.cache/shotcraft 로 받는다(350MB쯤).
set -e
C=7c8f06b; D="${SHOTCRAFT_DIR:-$HOME/.cache/shotcraft}"; F="${SV_FONTS:-$HOME/.cache/slide-video/fonts}"
prep(){
  if [ ! -f "$D/SKILL.md" ]; then mkdir -p "$D"; git -C "$D" init -q; git -C "$D" remote add origin https://github.com/Vincentwei1021/video-shotcraft 2>/dev/null || true
    git -C "$D" fetch -q --depth 1 origin HEAD; git -C "$D" checkout -q FETCH_HEAD
    case "$(git -C "$D" rev-parse HEAD)" in $C*) ;; *) echo "참고: 시험한 판($C)보다 새 판이다. 결과를 더 꼼꼼히 본다." >&2;; esac; fi
}
deps(){
  [ -d "$D/template/node_modules/@remotion/motion-blur" ] || (cd "$D/template" && npm ci --ignore-scripts --no-audit --no-fund --silent && npm i --no-save --ignore-scripts --no-audit --no-fund --silent @remotion/motion-blur@4.0.484)
  [ -d "$D/template/node_modules/@remotion/transitions" ] || (cd "$D/template" && npm i --no-save --ignore-scripts --no-audit --no-fund --silent @remotion/motion-blur@4.0.484 @remotion/transitions@4.0.484)
  mkdir -p "$F"; local css= u; for w in 500 700 900; do [ -s "$F/NotoSansKR-$w.ttf" ] && continue
    [ -n "$css" ] || css=$(curl -fsS -A "Wget/1.21" "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;900")
    u=$(echo "$css" | grep -A4 "font-weight: $w" | grep -o 'https://[^)]*\.ttf' | head -1); curl -fsS -o "$F/NotoSansKR-$w.ttf" "$u"; done
}
B="${CHROME:-}"; [ -n "$B" ] || for p in /opt/pw-browsers/chromium_headless_shell /opt/pw-browsers/chromium; do [ -f "$p" ] && B=$p && break; done
R=(--log=error); [ -n "$B" ] && R+=(--browser-executable="$B")
case "$1" in
list) prep; cd "$D/demos"; grep -rlE '^export const \w+_DUR(ATION)?\b' --include=*.tsx --exclude-dir=_legacy . | grep -i -- "${2:-.}" | sort | while read -r f; do echo "$(basename "$f" .tsx)  $(grep -m1 -oE '_DUR(ATION)?\b.*= *[0-9]+' "$f" | grep -oE '[0-9]+$')프레임  ${f#./}"; done;;
new) prep; deps; [ -n "$3" ] || { sed -n 2,9p "$0"; exit 1; }; [ -e "$3/src" ] && { echo "이미 있는 폴더: $3"; exit 1; }
  S=$(find "$D/demos" -name "$2.tsx" -not -path '*/_legacy/*' | head -1); [ -n "$S" ] || { echo "없는 샷: $2 (list 로 찾는다)"; exit 1; }
  P=${S#"$D"/demos/}; W=$(realpath -m "$3"); mkdir -p "$W/src/demos/$(dirname "$P")" "$W/public/textures/live" "$W/public/fonts"
  cp "$(dirname "$S")"/* "$W/src/demos/$(dirname "$P")/"; cp -r "$D/demos/_fixtures" "$D/demos/_textures" "$W/src/demos/"
  find "$D/demos/_textures" -maxdepth 1 -type f ! -name '*.json' -exec cp {} "$W/public/textures/live/" \;; cp "$F"/NotoSansKR-*.ttf "$W/public/fonts/"
  cp "$D/template/tsconfig.json" "$D/template/package.json" "$W/"; ln -s "$D/template/node_modules" "$W/node_modules"
  # 한글은 Noto Sans KR 로 나오게 글꼴 목록 끝에 끼운다
  find "$W/src/demos" -name '*.tsx' -exec sed -i -E "s/, *(sans-serif|serif|monospace)(['\"\`])/, NotoKR, \1\2/g" {} +
  V=$(grep -oE '^export const \w+_DUR(ATION)?\b' "$S" | head -1 | awk '{print $3}')
  cat > "$W/src/index.tsx" <<T
import React from 'react';
import { Composition, registerRoot, staticFile, delayRender, continueRender, cancelRender } from 'remotion';
import { $2, $V } from './demos/${P%.tsx}';
const h = delayRender('font');
Promise.all([500, 700, 900].map((w) => new FontFace('NotoKR', \`url(\${staticFile(\`fonts/NotoSansKR-\${w}.ttf\`)})\`, { weight: String(w) }).load().then((f) => document.fonts.add(f)))).then(() => continueRender(h), cancelRender);
registerRoot(() => <Composition id="Shot" component={$2} durationInFrames={$V} fps={30} width={1920} height={1080} />);
T
  echo "글 고칠 파일: $W/src/demos/$P";;
guide) G="$HOME/.cache/remotion-skills"; [ -d "$G/.git" ] || git clone -q --depth 1 https://github.com/remotion-dev/skills "$G"
  cd "$G/skills"; ls -d remotion-*/ | grep -v best-practices | while read -r d; do find "$PWD/$d" -name '*.md' -not -path '*/remotion-markup/remotion-maps/*'; done | { [ -n "$2" ] && xargs grep -li -- "$2" || cat; };;
blank) prep; deps; [ -n "$2" ] || { sed -n 2,9p "$0"; exit 1; }; [ -e "$2/src" ] && { echo "이미 있는 폴더: $2"; exit 1; }
  W=$(realpath -m "$2"); X=1920; Y=1080; [ -z "$3" ] || { X=1080; Y=1920; }; mkdir -p "$W/src" "$W/public/fonts"
  cp "$F"/NotoSansKR-*.ttf "$W/public/fonts/"; cp "$D/template/tsconfig.json" "$D/template/package.json" "$W/"; ln -s "$D/template/node_modules" "$W/node_modules"
  cp "$(dirname "$(realpath "$0")")/../assets/Main.tsx" "$W/src/"
  cat > "$W/src/index.tsx" <<T
import React from 'react';
import { Composition, registerRoot, staticFile, delayRender, continueRender, cancelRender } from 'remotion';
import { Main, DURATION } from './Main';
const h = delayRender('font');
Promise.all([500, 700, 900].map((w) => new FontFace('NotoKR', \`url(\${staticFile(\`fonts/NotoSansKR-\${w}.ttf\`)})\`, { weight: String(w) }).load().then((f) => document.fonts.add(f)))).then(() => continueRender(h), cancelRender);
registerRoot(() => <Composition id="Shot" component={Main} durationInFrames={DURATION} fps={30} width={$X} height={$Y} />);
T
  echo "그림은 $W/public/ 에 넣고 $W/src/Main.tsx 의 SCENES 를 고친다";;
snap) W=$(realpath "$2"); shift 2; cd "$W"; rm -f _s_*.jpg; npx remotion bundle src/index.tsx --out-dir=.b --log=error >/dev/null; n=0
  for f in "$@"; do npx remotion still .b Shot "_s_$(printf %02d $n).jpg" --image-format=jpeg --frame="$f" "${R[@]}" >/dev/null; n=$((n+1)); done
  ffmpeg -y -loglevel error -i _s_%02d.jpg -vf "scale=960:-1,tile=2x$(((n+1)/2))" -frames:v 1 _점검.jpg; rm -f _s_*.jpg; echo "$W/_점검.jpg";;
mp4) O=$(realpath -m "$3"); mkdir -p "$(dirname "$O")"; cd "$2"; npx remotion render src/index.tsx Shot "$O" --crf="${CRF:-16}" --muted "${R[@]}" >/dev/null
  ffprobe -v error -show_entries stream=width,height,r_frame_rate:format=duration,size -of csv=p=0 "$O";;
*) sed -n 2,9p "$0"; exit 1;;
esac
