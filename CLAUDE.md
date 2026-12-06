# CLAUDE.md

유튜브 채널 운영 스킬(`youtube-studio`)의 원본 저장소. 사용법은 README.md 참고.

## 구조

- `skills/youtube-studio/`: 스킬 원본. `.claude/skills/youtube-studio` 는 이 폴더를 가리키는 심볼릭 링크이므로 원본만 수정한다.
- `dist/youtube-studio.zip`: claude.ai 업로드용 패키지. 직접 수정하지 말고 `./build.sh` 로 다시 만든다.
- `templates/vlog-video/`: 브이로그 영상 제작 틀(모션그래픽·본편 이어 붙이기·세로 예고). 새 영상을 같은 스타일로 만들 때 `media/<편>/` 로 복사해 쓴다. 사용법은 그 폴더의 README.md.
- `templates/slide-video/`: 조사형 슬라이드 영상 제작 틀(PDF 슬라이드 → 직접 녹음 → 모션그래픽·자막 영상). 칭다오 마운자로 1·2편 방식. 사용법은 그 폴더의 README.md.
  - `templates/slide-video/self-voice/`: 직접 녹음 파일 하나로 본편(무음 편집·재녹음 끼우기·배경음악 덕킹)·쇼츠·썸네일·블로그 카드까지 만드는 틀. 일본 마운자로 속보 편 방식. 사용법은 그 폴더의 README.md.
  - `templates/slide-video/phone-mockup/`: 공식 페이지를 휴대폰 목업(직접 녹화) + 형광펜·확대 카드로 설명하는 틀과 유입용 쇼츠 규칙(결론은 쇼츠에서 말하지 않음). 게이트웨이 면세점 편 방식.
- **"이라도시 영상제작노하우"**: 사용자가 정한 이름(2026-11-29). 이 말이 나오거나 새 영상을 만들 때는 아래를 먼저 읽고 따른다.
  1. `templates/slide-video/phone-mockup/README.md` — 장표 글 최소·편마다 배경 바꾸기·내용 맞춤 사진·휴대폰 목업(직접 녹화)+형광펜·확대 카드·원고 txt와 장표 pdf 따로·3파트 확인·유입용 쇼츠(결론 숨김) 규칙
  - 2026-12-06 사용자 기본 규칙(비트코인 반등 편, 자세한 내용은 위 두 README의 "장표는 화면을 꽉 채운다" 항목): ① 글자를 크게 해서 장표가 화면을 꽉 채운다(영상에서 줄이거나 여백을 두지 않음) ② 장표 안에 출처 줄·"참고 이미지" 문구를 넣지 않는다(출처는 설명란) ③ 내용을 바로 떠올리게 하는 이미지를 우선 넣는다(기관 로고·큰 명칭·관련 사진) ④ 마지막 장표는 이라도시 채널 엔딩 장표(배너+프로필+채널명+구독·좋아요) ⑤ "여러분의 생각은?" 같은 의견 묻는 말은 쓰지 않는다
  2. `templates/slide-video/README.md` 의 "이라도시 AI음성" 절과 그 안의 "발음 사전"(시간·돈 한글 표기, 보냉빽 등)과 부분 재생성 주의
  3. `skills/youtube-studio/references/voice.md` — 말투와 내 형식
  - 같은 내용이 예약 작업 "일일 증시 이슈 롱폼"·"쿠팡 파트너스 쇼핑 쇼츠" 지시문에도 들어 있다. 규칙을 바꾸면 두 곳을 함께 고친다.
- **"이라도시 AI음성"**: AI 나레이션 고정 설정(힉스필드 minimax · keechang-standard · 발표형 나레이션). 사용자가 이 이름을 말하거나 AI 음성으로 나레이션·더빙을 요청하면 `templates/slide-video/README.md` 의 "이라도시 AI음성" 절을 그대로 따른다. 크레딧은 원고를 확정하고 견적을 알린 뒤 "진행"을 받고 쓴다. 도구·고정 엔딩 CTA 파일은 `templates/slide-video/ai-voice/`.

## 작업 규칙

- 스킬 파일을 바꾸면 `./build.sh` 를 실행해 `dist/youtube-studio.zip` 도 함께 커밋한다.
- `scripts/*.py` 는 파이썬 표준 라이브러리만 쓴다. 외부 패키지를 추가하지 않는다.
- 스크립트 원본은 Jake Schincariol의 youtube-agent-skill (MIT). `LICENSE-upstream` 을 지우지 않는다.
- 다른 계정 스킬과 일을 나눈다: 특정 영상 링크의 장면 분석은 `youtube-analyzer`, 쿠팡 쇼츠는 `coupang-affiliate-shorts`. 같은 기능을 이 스킬에 다시 넣지 않는다.
- 유튜브 자동 업로드는 넣지 않는다. 결과물은 복사·붙여넣기용이다.
- 투자 콘텐츠는 매수·매도 권유 없이 조건부로 쓰고 면책 문구를 넣는다.
- 공개 저장소다. 이메일·계정 ID·API 키 같은 개인 정보를 넣지 않는다.
- 문서와 스킬 결과물은 한국어로 작성하고, 사용자에게 하는 말도 한국어로 한다.
