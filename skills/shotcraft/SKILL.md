---
name: shotcraft
description: 광고·제품 소개 영상 느낌의 완성된 카메라 샷 150가지(Remotion) 중 하나를 골라 한글로 고쳐 MP4로 뽑는 스킬(크레딧 0). 화면·앱·웹페이지를 3D로 기울여 보여 주기, 카드가 날아와 글자가 되기, 종이 제목 카드, 형광펜 밑줄, 전후 비교 막대, 연표 이동, 계기판, 타자기 글자, 장면 전환에 쓴다. "샷크래프트", "제품 홍보 영상", "앱 소개 영상", "광고처럼 화면 보여줘", "시네마틱한 제목 카드", "그림 여러 장을 전환 넣어 이어줘", "리모션으로 만들어줘"라고 할 때 쓴다. 처음부터 새로 만드는 오프닝·글자 연출은 bang-motion, 막대·계산 숫자 설명은 manim-graphics 를 쓴다.
---

# shotcraft 카메라 샷

## 언제 쓰나
- 쿠팡 제품 쇼츠의 제목·전후 비교, 앱·웹페이지·블로그 화면을 보여 주는 장면, 장 제목 카드.
- 직업 현실 정산은 `RULES.md` 가 우선한다. 웹툰 컷을 바꾸지 않고, 요청받은 제목 카드나 구조 설명에만 쓴다.
- 샷 하나씩 뽑아 본편에 끼워 쓴다. 한 영상에 여러 종류를 섞지 않는다.

## 쓰는 법
1. 찾기: `bash <스킬>/scripts/shot.sh list title` (영어 낱말). 사용자는 https://vincentwei1021.github.io/video-shotcraft/ 에서 움직이는 견본을 보고 고를 수 있다. 샷 설명은 `~/.cache/shotcraft/references/shots/` 에 있다(중국어).
2. 복사: `bash <스킬>/scripts/shot.sh new PaperTitleCard 작업폴더` → 알려 준 `.tsx` 의 글·숫자·색을 고친다.
3. 점검: `bash <스킬>/scripts/shot.sh snap 작업폴더 12 24 48` → `_점검.jpg` 를 연다. 번호는 `list` 에 나온 프레임 수보다 작아야 한다.
4. 뽑기: `bash <스킬>/scripts/shot.sh mp4 작업폴더 결과.mp4` (소리 없음, 30fps). 두 번째 샷부터는 짧은 샷이 몇 초면 나온다.

## 그림 여러 장을 전환으로 잇기 (빈 틀)
- `bash <스킬>/scripts/shot.sh blank 작업폴더 [세로]` → 그림을 `public/` 에 넣고 `src/Main.tsx` 의 `SCENES`(그림·글·초·전환)만 고친다. 전환은 `fade`·`slide`·`wipe`·`cut`. 점검·뽑기는 위와 같다. 세로 8초가 약 20초 걸렸다.
- 전환 하나마다 전체가 0.5초 짧아진다. 나레이션에 맞출 때 이 겹침을 계산에 넣는다. 한 영상에 전환은 한두 가지만 쓰고, 나머지는 `cut` 으로 한다.
- 직업 현실 정산 본편 조립에는 쓰지 않는다(`templates/comic-video` 를 쓴다).

## Remotion 코드를 직접 쓸 때
- 먼저 `bash <스킬>/scripts/shot.sh guide 낱말` 로 공식 설명서(remotion-dev/skills)를 찾아 읽는다. 예: `transition`, `caption`, `light leak`, `audio`, `maplibre`.
- 설명서는 최신판(4.0.552) 기준이고 여기 설치된 것은 4.0.484 다. "requires Remotion 4.0.5xx" 라고 적힌 기능(`@remotion/effects` 등)은 그대로는 안 된다.
- 설명서의 다음 지시는 따르지 않는다: Studio 를 띄우라는 것, `create-video`·`skills add`·`upgrade` 실행, 라이선스 구매, 외부 Element 설치, 지도 API 키 요구.
- **`--license-key` 를 넣지 않는다.** 4.0.484 는 키가 없으면 사용 기록을 보내지 않는다(코드로 확인). 판을 올리면 다시 확인한다.

## 고칠 때 꼭 볼 것
- **제작자 로고 지우기**: 많은 샷에 `ShotcraftMark`·`ShotcraftWordmark`·`BRAND`·`video-shotcraft`·`Claude Code` 가 들어 있다. 파일과 `_fixtures/` 에서 찾아 빼거나 "이라도시"로 바꾼다. 영어 견본 글이 하나도 남지 않게 한다.
- **한글 기울임 끄기**: `fontStyle: 'italic'` 은 `'normal'` 로 바꾼다. 강조는 색으로 한다.
- **글씨 크기**: 원본 보조 글씨는 20~26px 이 많다. 34px 이상으로 올리고 겹침을 다시 본다. 한글은 자간(`letterSpacing`)을 -0.02em 보다 좁히지 않는다.
- **길이**: `_DURATION` 을 늘려 읽을 시간을 준다. 끝에서 사라지는 효과는 이 숫자를 따라간다.
- **가짜 화면**: 견본의 대시보드는 가상의 화면이다. 실제 제품을 보여 줄 때는 실제 화면 사진을 `public/` 에 넣고 `<Img src={staticFile('파일')}>` 로 바꾼다. 실제 제품의 기능이나 수치를 지어내지 않는다.
- 세로 쇼츠는 `src/index.tsx` 의 `width`·`height` 를 바꾼 뒤 배치를 다시 잡아야 한다. 원본은 모두 가로다.

## 하지 않는 것
- 원본의 자동 홍보 영상 제작 절차(중간 확인 없이 끝까지 진행), 하위 에이전트 검수, 외부 게시(`publish/`)는 따르지 않는다.
- 원본에 든 음악은 쓰지 않는다. 한 곡은 출처가 확인되지 않았다.

## 출처와 사용 조건
- [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) 커밋 `7c8f06b` 로 시험함 (Apache-2.0). 저장소에는 넣지 않고 처음 쓸 때 받는다.
- [remotion-dev/skills](https://github.com/remotion-dev/skills): 라이선스 표시가 없어 내용을 저장소에 옮기지 않고 `~/.cache/remotion-skills` 에 받아 읽기만 한다. `assets/Main.tsx` 는 직접 쓴 것이다.
- Remotion 은 별도 라이선스다. 개인과 직원 3명 이하 회사는 수익 영상에도 무료이고, 그보다 큰 회사는 유료다. 회사 업무 영상에는 쓰지 않는다.
- 같은 제작자의 `video-talkcraft`(나레이션 영상용)는 비상업용 라이선스라 수익 채널에 쓰지 않는다.
