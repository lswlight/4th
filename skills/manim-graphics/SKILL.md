---
name: manim-graphics
description: 파이썬 manim으로 숫자·계산·구조를 설명하는 애니메이션을 만들고 MP4로 뽑는 스킬(크레딧 0). 월급이 세금·월세로 나뉘는 막대, 세어 올라가는 금액, 항목별 비교, 꺾은선·막대그래프, 단계별 계산 과정, 도형으로 보여 주는 원리 설명에 쓴다. 가로(16:9)·쇼츠 세로(9:16)·배경 투명 출력을 지원한다. "숫자 그래픽 만들어줘", "계산 과정 보여주는 영상", "막대로 나눠서 보여줘", "manim으로"라고 할 때 쓴다. 오프닝·글자 연출·화려한 모션그래픽은 bang-motion, 멈춘 그림은 claude-drawing 을 쓴다.
---

# manim 숫자 그래픽

## 먼저 지킬 것
- `RULES.md` 가 있으면 그 규칙이 우선한다. 직업 현실 정산에서는 숫자·구조 설명 문장에만 쓰고 3화면 넘게 잇지 않는다(대본-23).
- 숫자는 대본과 똑같이 쓴다. 항목 합이 전체와 맞는지 `assert` 로 확인한다. "값" 대신 "가격·가치"로 쓴다.
- 보조 글씨는 화면에서 34px 이상. 화면 아래 자막 자리는 비운다.

## 만들기
1. `assets/pay_bar.py` 를 작업 폴더로 복사해 고친다(스킬 폴더 안의 파일은 고치지 않는다). 첫 줄은 `from kr import *`.
2. 뽑기: `bash <스킬>/scripts/render.sh 장면.py 클래스이름 결과.mp4 [wide|tall|alpha]`
   - 처음 한 번은 manim 설치에 20초쯤 걸린다(`setup.sh` 가 자동 실행, `~/.cache/manim-venv`). 세션이 바뀌면 다시 설치된다.
   - `wide` 1920×1080, `tall` 1080×1920, `alpha` 는 배경이 투명한 `.mov`(그림 위에 얹을 때). `FPS=60` 을 앞에 붙이면 60fps.
3. 결과 옆에 생기는 `<결과>_점검.jpg` 를 직접 열어 글자 겹침·잘림·빈 화면을 본다. 고치고 다시 뽑는다.

## 도우미 (`scripts/kr.py`)
- `T('글', 크기, 색, 굵기)`: Noto Sans KR 글자. 굵기는 `MEDIUM`·`BOLD`·`HEAVY`(`BLACK` 은 오류).
- `counter(tracker, '{:,}만 원')`: `tracker.animate.set_value(300)` 에 맞춰 세어 올라가는 숫자.
- 채널 색: `NAVY GOLD RED_ GREEN_ ORANGE_ BLUE_`.

## 나레이션에 맞추기
`self.play(..., run_time=초)` 와 `self.wait(초)` 를 더한 길이가 나레이션 조각 길이와 같게 한다. 소리는 넣지 않고 조립 단계에서 합친다.

## 주의
- 수식 전용 `MathTex`·`Tex`, 그리고 `DecimalNumber`·`Integer`·축 숫자는 LaTeX 가 있어야 한다. 이 스킬은 설치하지 않으므로 숫자는 `T()`·`counter()` 로 쓴다.
- `Text` 에 이모지를 넣지 않는다(글꼴에 없다).

## 출처
[ManimCommunity/manim](https://github.com/ManimCommunity/manim) 0.22.1 (MIT). 저장소에는 넣지 않고 쓸 때 PyPI 에서 받는다. 문서: https://docs.manim.community
