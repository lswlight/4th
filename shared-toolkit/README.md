# 이라도시 영상 제작 공용 도구 모음

> 동동이(ChatGPT, Codex)와 다른 AI가 클로드와 같은 방법으로 이라도시 영상을 만들 수 있게 정리한 안내서입니다.
> 결론부터: **이 폴더의 README와 AGENTS.md를 먼저 읽고, 실제 코드는 1번 저장소(lswlight/1st)와 4번 저장소(lswlight/4th)에서 가져다 씁니다.** 공용 도구는 모두 무료로 돌아갑니다.

## 1. 먼저 읽을 순서

| 순서 | 파일 | 무엇이 있나 |
|---|---|---|
| 1 | `AGENTS.md` | AI가 꼭 지킬 규칙(비용, 비밀 정보, 단계 순서). Codex는 이 파일을 자동으로 읽습니다. |
| 2 | `guides/01_대본_스토리보드_프롬프트.md` | 조사, 대본, 장면표, 그림 프롬프트 만드는 법 |
| 3 | `guides/02_나레이션_립싱크_모션_자막_편집.md` | 녹음, 받아쓰기, 입 모양, 움직이는 화면, 자막, 이어 붙이기 |
| 4 | `guides/03_썸네일_품질검수.md` | 썸네일 규칙, 단계별 점검표, 소리 점검 |
| 5 | `guides/04_민이_얼굴_체형_기준.md` | 해설자 민이를 늘 같은 사람으로 그리는 기준 |
| 6 | `guides/05_파일_관리_규칙.md` | 파일 이름, 드라이브 폴더, 판 번호, 지우는 규칙 |
| 7 | `guides/06_저장소_1번_4번_쓰는_법.md` | 두 저장소 안에 무엇이 있고 어떻게 받는지 |
| 8 | `guides/07_스킬_목록.md` | 스킬마다 SKILL.md 위치, 하는 일, 사용 예 |
| 9 | `pipeline/README.md` | 받아쓰기, 문장 자르기, 입 모양, 오려내기 코드(바로 도는 복사본) |
| 10 | `guides/08_립싱크_CPU_실행.md` | 립싱크 모델 공식 받는 곳, 설치 버전, CPU 설치 스크립트, 시험 방법, 민이 얼굴 보존 점검 |
| 11 | `guides/09_글자체_자막_기준.md` | 채널 글꼴 Pretendard Black, 1080p 크기, 외곽선, 색, 자리, 썸네일, 견본 그림 |

## 2. 클로드 전용 기능과 어느 AI나 쓸 수 있는 기능

| 구분 | 기능 | 누가 쓸 수 있나 | 비용 | 대신 쓸 무료 방법 |
|---|---|---|---|---|
| 클로드 전용 | Gmail, 드라이브, 캘린더 커넥터로 메일 읽고 보내기 | 클로드 | 0 | 각 AI의 자기 계정 기능 |
| 클로드 전용 | 예약 작업(정해진 시간에 자동 실행) | 클로드 | 0 | 없음(사람이 부탁) |
| 클로드 전용 | 힉스필드(Higgsfield) 그림, 영상, 음성 생성 | 클로드(연결된 계정) | **유료 크레딧** | 그림은 챗GPT 이미지 생성, 영상은 아래 무료 도구 |
| 클로드 전용 | 타입캐스트(Typecast) 음성 | 클로드(API 열쇠) | **유료 크레딧** | my-voice(Qwen3-TTS), 제미나이 음성 |
| 클로드 전용 | vidIQ | 클로드 | 크레딧 | 쓰지 않음(사용자 규칙) |
| 클로드 전용 | claude.ai에 올린 스킬 자동 실행 | 클로드 | 0 | SKILL.md를 읽고 같은 순서로 따라 하기 |
| 공용 | 대본 점검(`hookscore.py`, `title.py`, `scriptcheck.py`, `promptcheck.py`) | 모든 AI | 0 | 파이썬만 있으면 됨 |
| 공용 | 받아쓰기(faster-whisper) | 모든 AI | 0 | |
| 공용 | 내 목소리, 새 목소리 만들기(Qwen3-TTS) | 모든 AI | 0 | |
| 공용 | 입 모양 맞추기(LatentSync 1.5, MuseTalk 1.5) | 모든 AI(그래픽카드 없어도 됨, 느림) | 0 | |
| 공용 | 인물 오려내기(BiRefNet), 얼굴 점(MediaPipe) | 모든 AI | 0 | |
| 공용 | 움직이는 화면(HyperFrames, manim, bang-motion, shotcraft) | 모든 AI | 0 | |
| 공용 | 자막, 이어 붙이기, 소리 크기 맞추기(ffmpeg) | 모든 AI | 0 | |
| 공용 | 썸네일 글자 얹기(Pillow) | 모든 AI | 0 | |

자세한 이유는 `guides/07_스킬_목록.md` 끝에 있습니다.

## 3. 5분 만에 시작하기

```bash
# 1) 두 저장소 받기 (공개 저장소라 로그인 없이 받아짐)
git clone -b dongdong-toolkit https://github.com/lswlight/4th ~/irados/4th
git clone https://github.com/lswlight/1st ~/irados/1st
#    (다음부터 새로 받을 때는: bash ~/irados/4th/shared-toolkit/install/get_repos.sh ~/irados)

# 2) 기본 도구 설치 (무료: ffmpeg 확인, Pillow, numpy, faster-whisper, 한글 글꼴)
bash ~/irados/4th/shared-toolkit/install/install_core.sh

# 3) 잘 되는지 시험 (인터넷, 크레딧 없이 돎)
bash ~/irados/4th/shared-toolkit/examples/quick_test.sh ~/irados
```

무거운 도구(입 모양, 목소리 복제)는 필요할 때만 `install/install_ai.sh`로 설치합니다. 처음 한 번 모델을 받느라 몇 GB가 필요합니다.

## 4. 이 폴더에 넣지 않은 것

- API 열쇠, 비밀번호, 토큰, 메일 주소, 개인 녹음, 사진 원본. 공개 저장소라서 넣지 않습니다.
- 힉스필드, 타입캐스트를 부르는 코드의 열쇠. 코드는 저장소에 있지만 열쇠는 각자 환경 변수로 넣습니다.
- 민이 기준 사진 파일. 드라이브에만 있습니다(`guides/04` 참고).

## 5. 규칙이 서로 다를 때

1. 사용자(Lee)가 가장 최근에 직접 한 말
2. 1번 저장소 `CLAUDE.md`(최신 편 규칙, 2027-01-01까지)
3. 4번 저장소 `RULES.md`, `STYLE.md`, `CHECKLIST.md`
4. 이 안내서

이 안내서는 2027-01-01 기준 요약입니다. 저장소 규칙이 바뀌면 저장소 쪽이 맞습니다.
