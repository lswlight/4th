# CLAUDE.md

유튜브 채널 운영 스킬(`youtube-studio`)의 원본 저장소. 사용법은 README.md 참고.

## 구조

- `skills/youtube-studio/`: 스킬 원본. `.claude/skills/youtube-studio` 는 이 폴더를 가리키는 심볼릭 링크이므로 원본만 수정한다.
- `dist/youtube-studio.zip`: claude.ai 업로드용 패키지. 직접 수정하지 말고 `./build.sh` 로 다시 만든다.
- `templates/vlog-video/`: 브이로그 영상 제작 틀(모션그래픽·본편 이어 붙이기·세로 예고). 새 영상을 같은 스타일로 만들 때 `media/<편>/` 로 복사해 쓴다. 사용법은 그 폴더의 README.md.
- `templates/slide-video/`: 조사형 슬라이드 영상 제작 틀(PDF 슬라이드 → 직접 녹음 → 모션그래픽·자막 영상). 칭다오 마운자로 1·2편 방식. 사용법은 그 폴더의 README.md.
- `templates/comic-video/`: 만화풍 "직업 현실 정산" 영상 제작 틀(웹툰 컷 → 타입캐스트 나레이션·받아쓰기 점검 → 숫자 패널·자막·BGM 본편 → 실사 썸네일·쇼츠). 2탄·3탄·4탄 방식(4탄 실제 파일은 `examples/ep4/`). 사용법은 그 폴더의 README.md.
- `SERIES.md`: 직업 현실 정산 시리즈 편별 상태와 남은 일. 새 편을 시작하거나 이어 갈 때 먼저 읽는다. 단계별 Claude 1차 → Muse 검토(Google Drive 문서) 제작 흐름과 음성 전환일(2027-01-08부터 힉스필드 기본 음성)도 여기 있다.
- `skills/youtube-studio/references/story-video.md`: 가상 인물 스토리형 정산 영상(직업 현실 정산 시리즈)의 검토 규칙. 그림 일관성·나레이션과 화면·안내 문구·쇼츠 결과 숨기기. 이런 영상을 만들거나 검토할 때 먼저 읽는다.
- **"이라도시 AI음성"**: AI 나레이션 고정 설정(힉스필드 minimax · keechang-clean · 발표형 나레이션). 사용자가 이 이름을 말하거나 AI 음성으로 나레이션·더빙을 요청하면 `templates/slide-video/README.md` 의 "이라도시 AI음성" 절을 그대로 따른다. 크레딧은 원고를 확정하고 견적을 알린 뒤 "진행"을 받고 쓴다.

- **타입캐스트 API**: 라이트 요금제(월 200,000 크레딧, 1글자 1크레딧). 음성은 `templates/slide-video/typecast_tts.py` 로만 만든다. 기본 목소리는 사용자 본인 목소리 프리미엄 복제 `keechang-pro`(2026-12-08). **어느 대화에서든 타입캐스트를 쓸 때마다 만들기 전에 필요한 크레딧과 남은 크레딧을, 만든 뒤에 쓴 양과 남은 양을 사용자에게 알린다.** 월 크레딧을 넘게 되면 만들지 말고 멈춘 뒤 알린다(넘으면 자동 추가 결제). 자세한 것은 `templates/slide-video/README.md` 의 "타입캐스트 API" 절.

## 작업 규칙

- 스킬 파일을 바꾸면 `./build.sh` 를 실행해 `dist/youtube-studio.zip` 도 함께 커밋한다.
- `scripts/*.py` 는 파이썬 표준 라이브러리만 쓴다. 외부 패키지를 추가하지 않는다.
- 스크립트 원본은 Jake Schincariol의 youtube-agent-skill (MIT). `LICENSE-upstream` 을 지우지 않는다.
- 다른 계정 스킬과 일을 나눈다: 특정 영상 링크의 장면 분석은 `youtube-analyzer`, 쿠팡 쇼츠는 `coupang-affiliate-shorts`. 같은 기능을 이 스킬에 다시 넣지 않는다.
- **유료 크레딧(힉스필드·타입캐스트 등)**: 쓰기 전에 견적을 알리고 "진행"을 받는다. 쓴 뒤에는 바로 어느 서비스에서 얼마를 썼고 얼마 남았는지 알린다. 쓰지 않았으면 "크레딧 0"이라고 분명히 말한다.
- 유튜브 자동 업로드는 넣지 않는다. 결과물은 복사·붙여넣기용이다.
- 투자 콘텐츠는 매수·매도 권유 없이 조건부로 쓰고 면책 문구를 넣는다.
- 공개 저장소다. 이메일·계정 ID·API 키 같은 개인 정보를 넣지 않는다.
- 문서와 스킬 결과물은 한국어로 작성하고, 사용자에게 하는 말도 한국어로 한다.
