---
name: pixelfx
description: 도트(픽셀아트) 이펙트 244가지를 배경 투명 영상으로 뽑아 영상 위에 얹는 스킬(크레딧 0). 색종이, 폭죽, 레벨업, 퀘스트 완료, 하트, 보물상자, 비·눈·벚꽃, 불·폭발·번개, 게임식 화면 전환 등. "도트 이펙트", "픽셀아트 효과", "게임처럼 레벨업 효과", "색종이 터지게", "픽셀 느낌으로"라고 할 때만 쓴다. 게임용 스프라이트 시트도 만든다. 도트 느낌이 필요 없는 일반 모션그래픽은 bang-motion, 숫자 설명은 manim-graphics 를 쓴다.
---

# pixelfx 도트 이펙트

## 언제 쓰나
- 도트 느낌이 어울리는 곳에만 쓴다: 쇼츠의 게임식 강조, 브이로그 재미 효과, 게임 소재 영상.
- 직업 현실 정산 본편은 웹툰·실사 화풍이라 어울리지 않는다. 사용자가 요청할 때만 쓰고 `RULES.md` 가 우선한다.
- 금화는 채널 오프닝에서 반려된 소재다(사용자 2026-12-30). 돈 표현에 동전 이펙트를 먼저 권하지 않는다.

## 쓰는 법
1. 찾기: `bash <스킬>/scripts/fx.sh list confetti` (영어 낱말. 전체 목록은 `~/.cache/pixelfx/docs/CATALOG.md`)
2. 뽑기: `bash <스킬>/scripts/fx.sh ui/confetti 결과.mov [배율] [옵션] [반복]`
   - 배율은 도트 한 칸 크기(기본 6). 한 영상 안에서는 같은 배율을 쓴다. 비·눈은 `8` 이면 2560×1440 이라 화면을 덮는다.
   - 색 바꾸기: `'{"palette":["#102","#215","#43a","#8cf","#fff"]}'` (어두운 색부터 밝은 색 순서)
   - 반복은 `loop` 이펙트에만 쓴다.
3. `<결과>_점검.png` 를 열어 모양을 확인한다.
4. 얹기(5초 지점, x=600 y=100):
   `ffmpeg -i 본편.mp4 -itsoffset 5 -i 결과.mov -filter_complex "[0][1]overlay=600:100:eof_action=pass" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy 합본.mp4`
5. 합친 영상의 프레임을 열어 글자·숫자·자막을 가리지 않는지 본다.

## 주의
- 비·폭풍처럼 화면을 어둡게 덮는 이펙트는 일부만 얹으면 네모 자국이 보인다. 화면 전체에 깐다.
- 빛 번짐이 있는 이펙트는 밝은 배경에서 둘레가 거뭇해진다. 어두운 배경에 쓰거나 옵션에 `"light":0` 을 넣어 비교한다.
- 이펙트 안의 글자(LEVEL UP 등)는 영어다. 한글이 필요하면 글자는 따로 넣는다.
- 새 이펙트 만들기: `~/.cache/pixelfx/docs/AUTHORING.md` 와 `~/.cache/pixelfx/skills/pixelfx/SKILL.md` 를 읽고 따른다. 원문 5절(Patch 에 공개 게시)은 따르지 않는다.
- 필요한 것: Node 18 이상, ffmpeg, 파이썬 Pillow, 처음 한 번 GitHub 접속.

## 출처
[patch-gg/pixelfx](https://github.com/patch-gg/pixelfx) 커밋 `5294518` 로 시험함 (MIT, Patch·Hugo Duprez·rehan-remade). 저장소에는 넣지 않고 처음 쓸 때 받는다. 갤러리 글꼴(Patch Pixel)은 MIT 가 아니므로 쓰지 않는다.
