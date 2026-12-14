# comic-video: 만화풍 "직업 현실 정산" 영상 제작 틀

웹툰풍 그림 컷 + AI 나레이션 + 숫자 패널 + 자막 + 배경음악으로 15~18분 롱폼을 만들고, 같은 재료로 실사 썸네일과 60초 쇼츠까지 만드는 틀이다. "직업 현실 정산" 2탄(퇴근 후 배달)·3탄(무인매장) 방식이며, 들어 있는 예시 값은 3탄이다.

## 폴더 구성

새 편을 만들 때 이 폴더를 편 폴더(예: `~/<편이름>/`)로 복사한다. 스크립트는 모두 편 폴더 기준 상대 경로로 움직인다.

```
<편 폴더>/
  script.md          대본 (직접 작성)
  img/               그림: 01.png ~ NN.png, T.png(썸네일 배경), R1.png(실사 썸네일), C1~C3(참고 시트)
  bgm/               A_n.wav, B_n.wav (배경음악 두 곡, 직접 준비)
  prompts/cuts.py    컷 목록 → prompts.json·prompts.md
  tts/               read.py, gen.py, stt.py, stt_whisper.py
  build/             common.py, spec.py, build.py, cards.py, final.py, faces.py, autoplace.py
  thumb/             thumb.py(롱폼 1280x720), thumb_short.py(쇼츠 표지 1080x1920)
  shorts/            make_short.py(9:16, 약 60초)
```

`examples/ep4/` 에 4탄(편의점) 실제 작업 파일이 있다: `script.md`(근거 메모 + 대본), `cuts.py`(컷 프롬프트), `spec.py`(컷·패널 배치), `faces.json`·`signs.json`(얼굴·간판 상자), `upload.md`(제목·설명란·챕터·태그). 새 편은 이 파일들을 보고 같은 밀도로 만든다.

글꼴은 `templates/slide-video/get_fonts.sh` 로 받는다(`~/.cache/slide-video/fonts`). 필요한 도구: ffmpeg, Python Pillow, (받아쓰기 점검용) faster-whisper·numpy.

## 순서

1. **대본** `script.md`
   - 첫 줄 제목, `## 오프닝`, `## 1장. 제목` … `## 8장. 제목`, `## 엔딩 : 제목`. 장 안에서는 한 줄이 한 문장(한 녹음 조각)이다.
   - `(화면: …)`, `-`, `|`, `※` 로 시작하는 줄은 읽지 않는다.
   - 금액·기간 근거는 대본 위쪽 메모에 출처와 함께 적어 둔다(매물 호가, 기사, 공공 자료).
2. **그림** `prompts/cuts.py`
   - 화풍(STYLE), 인물 고정 묘사, 옷 세 벌(W/A/H), 가족(F), 배경(S)을 바꾸고 CUTS 에 컷을 적는다. 코드 글자로 프롬프트가 조립된다.
   - 힉스필드 `gpt_image_2_6`, 16:9, 장당 0.75크레딧. 인물 시트(C1·C2)와 배경 시트(C3)를 먼저 만들고, 이후 컷은 그 시트를 `image_references` 로 넣는다.
   - 프롬프트 끝에 반드시 붙인다: `IMPORTANT: one single image only, not a comic page, no multiple panels, no grid, no collage, no inset frames, no split screen. The reference sheets show appearance only; do not copy their layout.` (안 붙이면 여러 칸 만화 페이지가 나온다)
   - 매장 내부 컷에는 "Camera is INSIDE the store" 를 붙인다(안 그러면 바깥 구도가 반복된다).
   - 서울이 아닌 배경이면 `No N Seoul Tower, no Namsan Tower.` 를 붙인다.
   - **다 받은 뒤 사람 컷은 크게 키워서 손·팔 개수, 얼굴을 한 장씩 확인한다.** (3탄 27번 컷이 손 세 개로 나와 다시 그렸다. 다시 그릴 땐 `ANATOMY: exactly two arms and two hands` 를 넣고 동작을 손 단위로 적는다.)
3. **나레이션** `tts/`
   - `python3 read.py` → `pieces.json`. 숫자를 한글 읽기로 바꾼다(금액 "만이천 원", 소수 "오쩜사 프로"). 바꾸지 못한 숫자가 있으면 끝에 출력한다. 녹음 뒤 고칠 읽기는 `FIX` 에 넣는다.
   - `python3 gen.py` → 타입캐스트(`ssfm-v31`, 엉클 행크 `tc_602bd4fa8cfef478f1ceef0d`, tonedown, 템포 1.0) 녹음 `raw/`, 무음 다듬기·highpass·loudnorm -18.5 `n/`. 이미 있는 번호는 건너뛴다. API 키는 환경(프록시)에 둔다. 코드에 넣지 않는다.
   - 받아쓰기 점검 두 가지를 같이 돌리고, **둘 다 걸러낸 곳만** 실제 문제로 본다.
     - `python3 stt_whisper.py` : 로컬 faster-whisper(large-v3-turbo, int8). 숫자 비교 + 한글 유사도 0.93.
     - `python3 stt.py` : Gemini. 숫자를 빼먹는 버릇이 있고, 동시 요청이 많으면 빈 응답을 준다(2스레드).
   - "쩜/점", "프로/퍼센트" 같은 발음 차이는 받아쓰기로 못 가린다. 그 문장만 이어 붙여 사람이 듣는다.
   - **다 녹음한 뒤 문장을 빼거나 바꿀 때**는 `read.py` 를 다시 돌리지 않는다(번호가 밀려 `spec.py` 가 전부 어긋난다). `pieces.json` 에서 뺄 문장에 `"skip": true` 를 넣고, 바꿀 문장은 그 번호의 `disp`·`read` 만 고친 뒤 `raw/`·`n/` 의 그 번호 파일을 `old/` 로 옮기고 `gen.py 번호` 로 다시 녹음한다. `build.py` 는 skip 문장을 건너뛴다. `spec.py` 에서 skip 줄을 끝으로 쓰는 패널은 고쳐야 한다. `script.md` 도 같게 맞춘다.
   - 대본을 녹음 전에 고친 뒤에는 `read.py` 를 다시 돌리면 번호가 바뀐다. 이전 `pieces.json` 과 `raw/`·`n/` 을 백업하고, 같은 문장끼리 짝지어 녹음 파일 번호를 옮긴 뒤 새 문장만 녹음한다.
4. **본편 조립** `build/`
   - `common.py`: 문장 사이 0.8초(`GAP`), 장 앞 0.6초, 장 끝 1.4초. 장 사이에는 3초 장 카드가 들어간다.
   - `spec.py`: `SHOTS` (문장 번호, 찾을 글, 그림, 시작 확대, 끝 확대, 중심 x, 중심 y)와 `PANELS` (시작 문장, 찾을 글, 끝, 위치 right/left/rightlow/leftlow/center/top, 제목 또는 'big', 줄들). 금액은 줄을 하나씩 늘린 패널을 이어 붙여 쌓이듯 보이게 한다.
   - `python3 cards.py` (장 카드, TITLES 수정) → `python3 build.py` (장별, 장마다 몇 분) → `python3 final.py` (이어 붙이기 + 자막 + 배경음악, `out/full.mp4`).
   - **패널 자리 자동 고르기** (4탄부터. 3탄까지 패널이 오른쪽 위에 몰려 얼굴을 가렸다)
     - `python3 faces.py` → `faces.json`: 그림마다 머리 상자(0~1 비율). Gemini `gemini-3.5-flash-lite` 로 찾는다. 키는 환경(프록시) 또는 `GEMINI_API_KEY`. lite 모델은 머리 대신 몸 전체 상자를 자주 주므로, 결과를 그림 위에 그려 보고 틀린 것은 손으로 고친다.
     - 간판처럼 가리면 안 되는 곳은 `signs.json` 에 `{그림: [x0,y0,x1,y1]}` 로 적는다(없어도 된다).
     - `python3 autoplace.py` → `placement.json`: 확대(zoompan)를 반영해 패널마다 얼굴·간판을 가장 덜 가리는 자리를 고른다. 같은 제목이 이어지는 패널은 한 자리에 두고, 오래 떠 있는 패널은 컷이 바뀌는 곳에서만 자리를 옮긴다. 다 피하지 못한 패널은 겹침 값과 함께 출력된다.
     - `spec.py` 는 `placement.json` 이 있으면 `PANELS` 자리를 자동으로 바꾼다. 특정 패널을 직접 정하려면 `placement.json` 의 그 번호를 고친다.
   - **4줄이 넘는 목록은 위치를 `'full'` 로 둔다** (7탄): 화면 전체를 어둡게 깔고 가운데 큰 표를 띄운다. 처음 한두 줄은 작은 패널, 이어지는 줄부터 `'full'`. 자동 배치는 `'full'` 을 바꾸지 않는다.
   - 그래도 **패널이 얼굴을 가리지 않는지** 패널마다 한 프레임씩 뽑아 확인한다.
   - `final.py` 의 첫 8초 안내 문구(공개 자료로 재구성한 이야기)를 편에 맞게 고친다.
   - 업로드용: 1080p 원본은 500MB가 넘어 파일 전송(400MB 제한)이 안 된다. 2패스로 다시 압축해 보낸다(26분 기준 약 380MB, 글씨 화질 차이 없음).
     `ffmpeg -i out/full.mp4 -c:v libx264 -preset medium -b:v 1740k -pass 1 -an -f null /dev/null` → 같은 옵션으로 `-pass 2 -c:a aac -b:a 160k -movflags +faststart out/full_upload.mp4`. 미리보기는 `-vf scale=-2:540 -crf 27`.
5. **썸네일** `thumb/`
   - 롱폼 썸네일은 **실사**로 한다. 확정한 웹툰 썸네일 배경(T)을 참고 이미지로 넣고 "Photorealistic cinematic photograph, recreate the reference image exactly as a real-life photo: same composition, pose…" 로 R1.png 를 만든다. 왼쪽 45%는 글씨 자리로 비운다.
   - `thumb.py`: 왼쪽 어두운 그라데이션 + 큰 글씨 2줄(흰/노랑) + 알약. 글씨가 인물 팔에 닿으면 글씨 크기를 줄인다. 실사에서 인물이 작게 나오면 `box=(0.25, 0.245, 1.0, 1.0)` 처럼 오른쪽 아래를 잘라 키운다. 후보 3개(A·B·C)를 만들어 고르게 한다.
   - `thumb_short.py`: 실사 사진의 인물 쪽을 세로로 잘라 쇼츠 표지를 만든다.
6. **쇼츠** `shorts/make_short.py`
   - 본편 자막(`build/out/subs.srt`)에서 (시작 글, 끝 글, 빨간 태그) 구간을 골라 이어 붙인다. 60초 안팎으로 맞추고, 결말 금액은 숨기고 질문으로 끝낸다.
7. **업로드 문서**: 제목, 설명(다루는 것, 챕터 = 장 카드 시작 시각, 끝 질문, 면책 문구), 태그, 쇼츠 제목·설명을 한 파일로 정리한다.

## 지켜 온 규칙

- **한 장에 금액을 몰아 읽지 않는다.** 4탄 2장은 29문장 중 25문장에 금액이 나와 "숫자가 너무 많다"는 지적을 받고 14문장으로 줄였다. 항목별 금액(정산서, 고정비 목록)은 나레이션에서 "월세와 전기요금, 카드 수수료, 세금까지 388만 원"처럼 묶어 한 번만 말하고, 항목별 값은 패널 하나로 보여 준다. 한 장에 나레이션으로 읽는 금액은 6~8개 안쪽.
- 패널은 얼굴·간판을 가리지 않는다(4탄에서 오른쪽 위 고정 패널이 얼굴을 가려 `autoplace.py` 를 만들었다).

- 크레딧이 드는 일(그림, 녹음)은 견적을 먼저 알리고 "진행"을 받은 뒤 한다.
- 대본에 "숫자"라는 단어를 쓰지 않는다. 금액은 "만이천 원"처럼 읽힌다.
- 가짜 댓글·후기 같은 꾸민 증거를 넣지 않는다. 이야기는 "공개 자료를 바탕으로 재구성"했다고 영상과 설명란에 밝힌다.
- 돈·창업·투자 이야기는 권유 없이 쓰고 면책 문구를 넣는다.
- 지난 편 다시보기, 구독 요청 문구는 넣지 않는다(사용자 결정).
- 공개 저장소이므로 이 폴더에는 스크립트만 둔다. 그림·녹음·영상, 작업 기록(job id), API 키는 올리지 않는다.

## 최종본 전달

- `build/loud.py out/full.mp4 out/full_loud.mp4` : final.py 다음에 꼭 돌린다. 전체 음량을 유튜브 기준(-14 LUFS 근처, 최대 -1.5 dBTP)으로 올린다. 그대로 두면 -18 LUFS 안팎이라 다른 영상보다 조용하다(5탄 검토에서 지적). 영상은 다시 압축하지 않는다. 그다음 fit_size.py 는 full_loud.mp4 로 한다.
- `build/fit_size.py 입력.mp4 출력.mp4 390` : 롱폼 최종본을 사용자가 받을 수 있는 최대 용량에 맞춘다. 세 번째 인자로 목표 MiB(전달 한도 − 10, 지금 390)를 준다. 작으면 그대로 복사, 크면 1080p·소리 그대로 2패스 압축.
