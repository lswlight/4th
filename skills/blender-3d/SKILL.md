---
name: blender-3d
description: 블렌더 엔진(bpy)으로 진짜 3D 장면을 만들어 그림(PNG)이나 짧은 영상(MP4)으로 뽑는 스킬(크레딧 0). 입체 막대·물건·기계 구조·단면·로고를 조명과 그림자까지 넣어 보여 주고 카메라를 움직일 때, 물건이 떨어지고 부딪치고 쌓이는 물리 장면에 쓴다. "3D로 만들어줘", "블렌더", "입체로 보여줘", "카메라가 도는 3D 장면"이라고 할 때 쓴다. 평면 숫자 그래픽은 manim-graphics, 글자 연출은 bang-motion, 앱·제품 화면 샷은 shotcraft 가 훨씬 빠르다. 사람 캐릭터나 실사 인물은 만들지 못한다.
---

# blender-3d

## 쓰는 법
1. `assets/bars.py`(입체 월급 막대)를 작업 폴더에 복사해 고친다. 도우미는 `scripts/kit.py`: `start` `mat` `box` `cyl` `text` `light` `camera` `key` `finish`. 더 필요한 것은 `bpy` 를 직접 쓴다.
   - 떨어지고 부딪치는 장면은 `assets/drop.py` 를 고친다. `physics(물체)` 를 붙이고 `finish()` 앞에 `bake()` 를 부른다. 바닥은 `start(floor=None)` 으로 빼고 `physics(상자, moving=False)` 한 장만 둔다(두 장이 겹치면 까맣게 나온다).
2. 빠르게 보기: `Q=low bash <스킬>/scripts/run.sh 장면.py still 60 점검.png` → 열어서 겹침, 글자 읽힘, 잘림을 본다. 처음·중간·끝 프레임을 모두 본다.
3. 뽑기: `bash <스킬>/scripts/run.sh 장면.py mp4 결과.mp4` (기본 1280×720, `Q=high` 1920×1080, 세로는 `TALL=1`). 소리 없음.

## 걸리는 시간 (그래픽카드 없는 클라우드, 실측)
- 720p 한 장은 약 4초다. 뽑기 전에 `still` 로 한 장 시간을 재고 프레임 수를 곱해 사용자에게 알린다. 오래 걸리면 백그라운드로 돌린다.
- 3D 는 짧은 장면(2~5초)이나 멈춘 그림에 쓴다. 긴 영상 전체를 3D 로 만들지 않는다.
- EEVEE 엔진은 여기서 오히려 느리다(1080p 한 장 약 60초). Cycles 를 그대로 쓴다.

## 주의
- 한글 글자는 두께가 두꺼우면 뭉개진다. `text()` 의 얇은 두께와 카메라를 보는 설정을 유지한다. 정확히 읽혀야 하는 숫자는 렌더 뒤에 자막으로 넣는 편이 낫다.
- 직업 현실 정산은 `RULES.md` 가 우선한다. 웹툰 화풍과 다르므로 요청받은 구조 설명에만 쓴다.
- 회사 설비나 공정을 그릴 때 이 저장소는 **공개**다. 회사 도면·조건·장면 파일을 여기에 커밋하지 않는다.

## 사용자 컴퓨터의 블렌더와 연결 (mcp-for-blender)
[ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)(GPL-3.0)는 **사용자 컴퓨터에 켜 둔 블렌더**를 Claude 가 조종하게 하는 도구다. 클라우드 세션에서는 쓸 수 없고 이 스킬이 대신한다. 이 스킬에는 이 도구의 코드가 들어 있지 않고 아무것도 전송하지 않는다.
- 사용자가 자기 컴퓨터에 설치하길 원하면 **전송을 끈 설정으로만** 안내한다. 자동 설치(`setup`)는 끄는 설정을 넣지 않으니, 애드온만 `uvx mcp-for-blender install-addon` 으로 넣고 Claude 데스크톱 설정에는 아래를 직접 넣는다. `env` 줄이 익명 사용 기록까지 막는다.
  `"blender": {"command": "uvx", "args": ["mcp-for-blender"], "env": {"DISABLE_TELEMETRY": "true"}}`
- "telemetry consent" 를 켜면 요청 문장·코드·화면이 제작자에게 가고 AI 학습과 공개 자료에 쓰일 수 있다. 켜지 않는다.
- Meshy·Tripo·Hyper3D·영상 생성과 Premium 은 유료다. 견적을 알리고 "진행"을 받은 뒤에만 쓴다.

## 출처
물리 장면은 [react-three-rapier](https://github.com/pmndrs/react-three-rapier)(MIT) 를 검토한 뒤 블렌더의 물리 기능으로 대신했다. 그 도구는 웹사이트·웹 게임을 만들 때만 필요하다.

엔진은 PyPI 의 `bpy` 5.3.1(블렌더 재단, GPL)이고 처음 쓸 때 `~/.cache/blender-venv` 에 받는다(1GB쯤). 만든 그림과 영상에는 GPL 이 적용되지 않는다. 도우미와 보기는 이 채널용으로 새로 썼다.
