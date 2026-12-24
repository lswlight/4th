# 이야기 영상(직업 현실 정산) 조립 스크립트

10탄 마운자로 동네 약국 본편을 조립한 스크립트 원본입니다. 9탄 저가 커피 스크립트를 고쳐 만들었습니다.
규칙은 `skills/youtube-studio/references/story-video.md` 8절(조립-1~18)을 따릅니다.

## 쓰는 법

`media/<편>/build/` 에 복사해서 씁니다. 스크립트는 자기 폴더의 한 단계 위(`media/<편>/`)를 기준으로 파일을 찾습니다.
필요한 것: `script_final.txt`, `narr/raw/*.wav`, `narr/cuts.json`, `narr/stt/*.json`, `narr/redo/`, `prompts/cuts_v5.md`, `images/*.png`(2688x1512)

| 순서 | 명령 | 하는 일 |
| :-- | :-- | :-- |
| 1 | `python3 align.py` | 대본 줄 ↔ 파트 음성, 경계는 가장 긴 무음 가운데 → `lines.json` |
| 2 | `python3 -I redo_words.py` | 재녹음 문장 낱말 시각(faster-whisper, 무료) |
| 3 | `python3 audio.py` | 줄마다 자르기, 앞 0.04·뒤 0.10초, 줄 안 쉼 0.9초 넘으면 0.6초 → `clips/` |
| 4 | `python3 timeline.py` | 장 카드 3초, 화면 대응표, 긴 줄 나누기 → `timeline.json` |
| 5 | `python3 subs.py` | 자막(대본 원문, 한 줄 28자 이하, `subs_manual.txt` 수동 나눔) |
| 6 | `python3 gfx.py [--last] [Gxx…]` | 모션그래픽 → `gfx/` (`--last` 는 마지막 화면 PNG만, 검수용) |
| 7 | `python3 render.py cards` / `audio` / `sections [번호…]` / `final` | 장 카드, 음량 −14 LUFS, 장별 영상, 최종 합치기 + 자막 |

편마다 바꾸는 곳: `timeline.py` 의 `SPLIT`·`AFTER`, `gfx.py` 의 `STEPS`·그래픽 함수, `render.py` 의 패널·화면 자막 목록과 `DOOR`, `subs_manual.txt`.

## 쇼츠 (`shorts_mk.py`)

9탄 저가 커피 쇼츠를 만든 스크립트입니다(택시기사 쇼츠 방식). 본편 `render.py` 를 `NOSUB=1` 로 불러 자막 없는 화면을 다시 그리고, 1080x1920 위에 그림(640px부터)·첫 화면 질문·빨간 태그·고지문을 얹은 뒤 세로 자막(ASS, 1330px부터, 한 줄 18자 이하·최대 3줄)을 입힙니다. 규칙은 story-video.md 4절(쇼츠-7-2~7-5).

편마다 바꾸는 곳: 경로 `B`·`S`, `SEG`(문장 번호·태그·첫 화면 여부·화면 잘라 쓸 구간), 첫 화면 그림, 질문 문구, 줄바꿈 금지 낱말, 마지막 `volume`(−14 LUFS 맞춤).
