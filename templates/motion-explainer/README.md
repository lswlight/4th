# 모션그래픽 해설 영상 제작 틀 (마운자로 나라별 가격 편에서 만든 것)

조사형 대본을 **AI음성 → 장면별 HTML 모션그래픽 → 자막·배경음악 → 본편(16:9) + 쇼츠(9:16)** 로 만드는 틀이다.
녹음 없이 AI음성으로 만들고, 표·지도·막대그래프·돈의 흐름 같은 인포그래픽이 많은 경제 다큐형 영상에 맞다.
사람이 직접 녹음하는 슬라이드 영상은 `templates/slide-video/` 를 쓴다.

새 영상은 이 폴더를 `media/<편>/` 로 복사해서 쓴다. `media/` 는 저장소에 올라가지 않는다.

## 진행 순서

1. **대본**: 장면마다 `**[장면 1-2] …**` 제목, 화면 지시, `▶ 음성` 블록을 쓴다.
   - 음성 원고는 AI가 그대로 읽는다. 숫자는 한글로 쓴다(백오십만 원). 용량은 "이쩜오밀리"처럼 쓴다. **발음 사전은 `templates/slide-video/README.md` "이라도시 AI음성" 절의 표를 그대로 따른다**(티르제파타이드·정까·비급여·약가 등).
   - 영문 약 이름은 영문 그대로 둔다(Mounjaro). 영어 약어가 잘못 읽히면 한글 발음으로 바꾼다(지엘피원).
2. **원고 뽑기**: `python3 extract_narr.py script.md` → `narr.json`. 장면 순서가 곧 음성 파일 번호다.
3. **AI음성**: 장면마다 한 파일씩 만들어 `ai/s00.mp3 …` 로 저장한다.
   - 이라도시 AI음성은 힉스필드 `text2speech_v2`, variant `minimax`, voice_type `element` 이다. 이라도시 음성 요소는 힉스필드에서 이름으로 찾는다.
   - 한 번에 6개까지 동시에 보낸다. 더 많이 보내면 속도 제한에 걸린다.
4. **받아쓰기**: `python3 stt_all.py` → `stt.json`. 잘못 읽힌 곳은 그 장면만 다시 만든다.
   - small 모델은 고유명사를 잘못 받아쓴다(이라도시→이라돗). 발음이 의심되면 medium 모델로 한 번 더 확인한다.
5. **장면 만들기**: `web/example_scenes.py` 를 `web/scenes.py` 로 복사해 고친다. `python3 scenes.py` → `web/s/*.html`, `web/spec.json`.
6. **미리보기**: `cd web && node preview.js` 를 실행하면 마지막 단계 화면이 `pv/` 에 저장된다.
   - 모든 단계를 보려면 `ALL=1 node preview.js 3-1,4-3` 처럼 장면을 지정한다.
   - 겹침, 잘림, 빈 공간을 여기서 잡는다.
7. **타임라인·음성·자막**: `python3 build.py` → `web/timeline.json`, `out/narr.wav`, `out/subs.ass`.
   - 큐를 못 찾으면 `!! cue miss` 가 나온다. 받아쓰기 철자로 큐를 고치거나, 비율(0.4)로 바꾼다.
8. **렌더링**: `cd web && node render.js "" ../out/video.mp4` 를 실행한다. 18분 영상이 이 컨테이너에서 약 20분 걸린다.
9. **배경음악·합치기**: 아래 명령을 실행한다.
10. **쇼츠**: `shorts/` 예시를 고쳐 만든다(아래).
11. **업로드 정보**: 설명란에 출처와 챕터를 넣는다. 챕터 시각은 `timeline.json` 의 파트 카드 시작 시각이다.

## 장면 문법 (`scenes.py`)

```python
h  = part(3, '🇰🇷 한국') + meta('2.5mg · 4주 기준 · 2026.12')          # 왼쪽 위 PART 띠, 오른쪽 위 기준
h += A(0, 80, 140, '<div class="h2">제목</div>')                         # 단계 0에 나타남
h += A(1, 80, 300, '<div class="card">…' + cnt(278066, suf='원') + '</div>', a='pop', o=4)  # 단계 1에 튀어나오고 단계 4에 사라짐
add('3-1', 6, page(h), [0, '공급가', '약국|판매가', 0.7])              # 장면 id, 음성 번호, html, 단계 큐
```

- **`A(s, x, y, html, a, o)`**: 1920×1080 좌표에 놓는 요소다. 단계 `s` 에 나타나고 단계 `o` 에 사라진다.
  - 애니메이션 `a` 는 `fade`, `pop`, `left`, `right`, `grow`(가로 막대), `growy`, `draw`(SVG 선), `zoom`, `none` 중 하나다.
- **`cnt(v)`**: 숫자를 0부터 올라가게 보여 준다(`data-count`).
- **강조 테두리**: `data-glow="k"` 를 주면 단계 k에 노란 테두리가 빛난다.
- **큐**: `0` 은 장면 시작이다. `'단어|다른표기'` 는 원고에서 앞 큐 다음에 처음 나오는 단어다. `0.4` 는 음성 길이의 40% 지점이다.
- **`page(h, bg='q01_1')`**: 배경 사진(`web/img/q01_1.jpg`)에 어두운 막을 깐다.
  - 사진은 `templates/slide-video/fetch_photos.py`(Unsplash)로 받는다.
  - 화면에 출처나 'AI 생성' 글자는 넣지 않는다. 출처는 설명란에만 둔다.
- **도우미**: `tile()`(국기 가격 카드), `qcard()`(노란 질문 카드), `partcard()`(파트 시작 카드), `bar()`·`rng()`(가로 막대·범위 막대), `worldmap()`(지도).
  - 사용 예는 `example_scenes.py` 에 있다.
- **지도**: `cd web && npm i && node mapgen.mjs` → `maps.json`. 나라 번호(ISO 숫자)와 중심점은 `mapgen.mjs` 에서 바꾼다.

## 모바일 기준 디자인 규칙

- 제목과 큰 숫자는 **도현체**(`font-family:BH,N`), 본문은 **Noto Sans KR**(500/700/900)이다. 이라도시 다른 영상과 같다.
  - 도현체에 없는 글자(·)는 Noto로 자동으로 바뀐다.
- 글자 크기는 본문 36px 이상, 카드 숫자 88px 이상으로 한다. 한 화면에 큰 숫자 하나가 주인공이 되게 한다.
- 화면 내용은 y≈880 위에 둔다. 아래는 자막 자리다.
- 가격 장표에는 `공식`·`보도`·`추정`·`분석` 태그(`tag()`)와 기준일·환율(`meta()`)을 붙인다.
- 자막은 Noto Sans KR 굵게 58px에 반투명 검정 박스다(`build.py` 의 Style).

## 합치기 명령

```bash
python3 make_bgm.py 1090 out/bgm.wav       # 저작권 걱정 없는 잔잔한 배경음악(길이 초)
D=<timeline 마지막 start+dur>
ffmpeg -i out/narr.wav -i out/bgm.wav -filter_complex "[1:a]aresample=48000,volume=0.16,afade=t=in:d=2,afade=t=out:st=$((D-4)):d=4,atrim=0:$D[b];[0:a]atrim=0:$D,asplit[n][sc];[b][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[bd];[n][bd]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11" -ac 2 -c:a aac -b:a 192k out/mix.m4a
ffmpeg -i out/video.mp4 -i out/mix.m4a -vf "ass=out/subs.ass:fontsdir=web/fonts" -map 0:v -map 1:a -c:v libx264 -crf 19 -pix_fmt yuv420p -profile:v high -c:a copy -movflags +faststart final.mp4
```

## 쇼츠 (`shorts/`, 1080×1920)

- 구성은 6줄 안팎, 45~55초다. 이라도시 엔딩 카드 4.5초가 끝에 붙는다.
  - 첫 2초에 가장 센 숫자 대비를 보여 준다(훅).
  - 다음 줄에서 반전을 준다("?!").
  - 이어서 조건을 단다("단!").
  - 그다음 이유를 말한다.
  - 마지막 줄은 본편으로 이끄는 질문이다.
- 위쪽에 두 줄 제목(도현체, 검은 외곽선)을 고정한다. 가운데(y 480~1240)는 장면이다.
  - y 1300에 흰 박스 자막을 넣고, 아래에 채널 이름을 넣는다.
- `example_scenes.py` → `s/*.html`, `spec.json` 을 만든다.
- 줄마다 AI음성 `ai/v0.mp3 …` 를 만들고 받아쓰기한다(`stt.json`). `stt_all.py` 에서 파일 이름만 `ai/v{i}.mp3` 로 바꿔 쓴다.
- `example_build.py` 를 실행하면 `timeline.json`, `narr.wav`, `subs.ass`, `card.png`(엔딩)가 나온다.
  - 자막은 쉼표·마침표 단위로 끊고, 13자가 넘으면 두 줄로 나눈다. "30만 원"은 줄바꿈하지 않는다.
- `node render.js "" video.mp4` 로 렌더링한 뒤, 엔딩 카드와 합치고 자막·배경음악을 입힌다(`-14 LUFS`).

## 준비

```bash
bash ../slide-video/get_fonts.sh   # Noto Sans KR 500/700/900, 도현체
mkdir -p web/fonts && cp ~/.cache/slide-video/fonts/{NotoSansKR-500,NotoSansKR-700,NotoSansKR-900,DoHyeon-Regular}.ttf web/fonts/
pip list | grep -i faster-whisper  # 받아쓰기
node -e "require('playwright')"    # 렌더링(이 환경에는 이미 있다)
```

- `web/img/` 에 배경 사진과 채널 카드(`irado_card.png`)를 넣는다. 저장소에는 올리지 않는다.
- 결과물은 복사·붙여넣기용이다. 유튜브 자동 업로드는 하지 않는다.
- 투자·의약 콘텐츠는 권유 없이 조건부로 쓴다. 끝 장면에 면책 문구(의학적 조언 아님, 의사와 상의, 협찬 아님, 기준일)를 넣는다.
