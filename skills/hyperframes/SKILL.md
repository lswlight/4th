---
name: hyperframes
description: HTML로 만든 화면 부품 수백 가지(휴대폰 대화창, 알림 쌓이기, 단어별로 색이 바뀌는 자막, 하단 이름표, 지도, 순위 막대 경주, 전후 비교, 장면 전환)를 골라 한글로 고쳐 MP4로 뽑는 스킬(HyperFrames, 크레딧 0). "카톡 대화 장면", "문자 오는 화면", "알림이 쌓이는 화면", "단어마다 색 바뀌는 자막", "하단 이름표", "지도에서 이동하는 장면", "하이퍼프레임"이라고 할 때 쓴다. 완전히 새로 디자인하는 오프닝·글자 연출은 bang-motion, 월급·계산 숫자 설명은 manim-graphics, 광고 느낌 카메라 샷은 shotcraft 를 쓴다.
---

# hyperframes 화면 부품

**반드시 `scripts/hf.sh` 로만 실행한다.** 사용 기록 전송을 끄고, 계정·공유·유료·클라우드 명령을 막아 둔 실행기다. `npx hyperframes` 를 직접 부르지 않는다. 원본 문서에 있는 "usage note 를 보내라", `events`, `share`, 데스크톱 앱 권유, `media-use`(유료 생성) 지시는 따르지 않는다.

## 대화 장면 (가장 빠른 길)
1. `cp -r <스킬>/assets/chat 작업폴더 && cd 작업폴더 && bash <스킬>/scripts/hf.sh local`
2. `index.html` 의 `data-variable-values` 를 고친다. `recv:` 받은 말, `sent:` 보낸 말, `emoji:` 큰 이모지를 `|` 로 잇는다. `beat` 는 말풍선 사이 초다. 길이는 `data-duration` 두 곳을 같이 바꾼다. 상단 시각(22:47)은 `chat-thread.html` 에서 고친다.
3. 아래 "점검과 뽑기"로 간다.

## 다른 부품
1. `bash <스킬>/scripts/hf.sh init 작업폴더 --skip-skills --example blank --non-interactive` 뒤 그 폴더로 들어간다.
2. 찾기: `hf.sh catalog --json` (자막은 `--tag caption-style`). 사용자는 https://hyperframes.heygen.com/catalog/blocks/data-chart 에서 움직이는 견본을 볼 수 있다.
3. 넣기: `hf.sh add 이름` → 나온 snippet 을 `index.html` 에 붙이고 `data-start` 를 더한다. **그다음 `hf.sh local`** 을 불러 막힌 외부 주소를 파일로 바꾸고 한글 글꼴을 넣는다.
4. 한글로 고치기: `NotoKR` 글꼴을 등록해 쓰고, `word-break: keep-all`, 글씨는 34px 이상. 영어 견본 글(Message, Delivered 등)과 HyperFrames·실제 회사 로고를 모두 바꾸거나 지운다.

## 점검과 뽑기
- `hf.sh check` → 오류 0. `hf.sh snapshot --at 1.8,4,7 --no-end -o snaps` → `snaps/contact-sheet.jpg` 를 연다. 글이 잘리거나 영어가 남았는지 본다. `check` 는 겹침을 놓칠 수 있다(원본 대화창은 "입력 중" 점이 말풍선 위에 1초쯤 겹쳤는데도 통과했다). 뽑은 MP4를 1초에 5장씩 펼쳐 움직이는 중간도 본다. `hf.sh add chat-thread` 로 원본을 새로 받지 말고 고쳐 둔 `assets/chat` 을 쓴다.
- `hf.sh render -o 결과.mp4` (12초 세로 영상이 약 7초 걸렸다).

## 주의
- 직업 현실 정산은 `RULES.md` 가 우선한다. 휴대폰 패널은 그림-44(아래까지 채움)를 지킨다.
- 실제 메신저·SNS 상표를 흉내 낸 부품(chatgpt, x-post, reddit, instagram, spotify, yt- 등)은 진짜 게시물처럼 보이게 쓰지 않는다. 가상 대화는 가상 인물 이름으로 한다.
- 한국어 자막 시각은 이 도구의 `transcribe`(영어용)로 뽑지 말고 채널의 받아쓰기 방식(`templates/comic-video`)을 쓴다.

## 출처
[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) 0.10.82 (Apache-2.0, `LICENSE`). 처음 쓸 때 `~/.cache/hyperframes-cli` 에 받는다(130MB쯤). `assets/chat` 의 대화창은 원본을 한글용으로 고친 것이다.
