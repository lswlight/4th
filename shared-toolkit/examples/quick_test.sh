#!/usr/bin/env bash
# 도구가 잘 도는지 시험 (인터넷, 크레딧 없이). 사용: bash quick_test.sh [저장소 폴더, 기본 ~/irados]
set -euo pipefail
R="${1:-$HOME/irados}"; T="$R/4th/shared-toolkit"; S="$R/4th/skills/youtube-studio/scripts"
W="$(mktemp -d)"; mkdir -p "$W/sample"; cp "$T/examples/scenes_example.json" "$W/"
echo "1) 훅 점수";        python3 "$S/hookscore.py" --hook "월급 300 이하 직장인이시라면, 이것 하나만 확인하세요." | tail -3
echo "2) 제목 잘림";      python3 "$S/title.py" --title "택시 기사 월급 312만 원, 진짜 남는 돈은" --thumb "진짜 남는 돈?" | tail -3
echo "3) 시험 그림, 소리 만들기"
python3 - "$W/sample" <<'PY'
import sys
from PIL import Image, ImageDraw
for i, c in enumerate([(30, 40, 90), (90, 50, 40)]):
    im = Image.new("RGB", (1672, 941), c); d = ImageDraw.Draw(im); d.ellipse((1150, 180, 1500, 820), fill=(225, 195, 165))
    im.save(f"{sys.argv[1]}/00{i+1}.png")
PY
ffmpeg -v error -f lavfi -i "sine=frequency=220:duration=2.5" "$W/sample/001.wav"
echo "4) 영상 만들기";    python3 "$T/tools/make_video.py" "$W/scenes_example.json" "$W/test.mp4"
echo "5) 소리 크기";      bash "$T/tools/voice_tools.sh" loud "$W/test.mp4"
echo "6) 썸네일 글자";    python3 "$T/tools/thumb_text.py" "$W/sample/002.png" "$W/thumb.png" "월급 [312만 원]" "남는 돈은?"
echo "7) 비밀 정보 점검"; python3 "$T/tools/secret_check.py" "$T"
echo "끝: 결과는 $W"
