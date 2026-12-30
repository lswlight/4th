---
name: claude-drawing
description: 이미지 생성 모델 없이 파이썬 코드로 그림을 직접 그리는 스킬(크레딧 0, 화풍 83가지). 수묵화, 수채화, 유화, 색연필, 크레용, 그림책, 종이 콜라주, 점토, 픽셀 아트, 칠판, 우키요에, 스테인드글라스, 청사진 도면, 플랫 벡터, UI 카드 등. "코드로 그려줘", "네가 직접 그려줘", "크레딧 없이 그림 그려줘", "claude drawing", "claude绘图"라고 하거나 위 화풍의 삽화, 배경, 그림책 페이지, 그려지는 과정 GIF를 코드로 만들어 달라고 할 때 쓴다. 사진 같은 실사, 힉스필드 같은 생성 모델을 쓰는 그림, 데이터 차트에는 쓰지 않는다.
---

# Claude Drawing (코드로 그림 그리기)

numpy와 Pillow만으로 붓·물감·종이를 계산해 그린다. 같은 시드면 같은 그림이 나오고, 단계별 그림을 저장해 그려지는 과정을 애니메이션으로 만들 수 있다.

`references/` 문서는 원문이 중국어다. 읽고 따르되 사용자에게는 한국어로 말한다.

## 준비

```bash
python3 -c "import numpy, PIL" || pip install -r <스킬 폴더>/requirements.txt
```

**한글 글꼴을 꼭 지정한다.** 기본 탐색은 중국어 글꼴 위주라 못 찾으면 한글이 네모로 나온다. 한글이 들어 있는 글꼴 경로를 `INKPAINT_FONT` 와 `INKPAINT_FONT_CJK_SANS` 에 넣는다(`fc-list :lang=ko` 로 찾는다). 화풍별 전용 변수(`INKPAINT_FONT_...`)는 해당 `lib/<모듈>.py` 에서 확인한다.

## 순서

1. **화풍을 고른다.** 사용자가 정했으면 그대로, 아니면 아래 표와 `references/choosing.md` 로 고른다. 모양은 `docs/thumbs/<예제>.jpg` 를 열어 확인한다.
2. **그 화풍 문서만 읽는다**: `references/styles/<모듈>.md`(예제, 도구 사용법, 자주 생기는 문제)와 `references/common.md`. 다른 화풍 문서는 읽지 않는다.
3. **구도를 정한다**: 먼 곳 → 중간 → 주인공 → 앞, 시선이 갈 곳, 여백, 강조색 한두 곳, 글자 자리. 그림이 내용을 설명해야 한다.
4. **가장 가까운 `examples/<예제>.py` 를 작업 폴더로 복사해 고친다.** 스킬 폴더 안의 파일은 고치지 않는다. 복사본은 `sys.path` 의 `lib` 경로를 이 스킬의 `lib` 절대 경로로 바꾼다.
5. **그리고 직접 본다**: `python3 scene.py out.png`. PNG를 열어 문서의 "자주 생기는 문제"와 하나씩 대조하고, 눈에 띄는 것부터 2~4번 고친다. 이전 판은 `_v1`, `_v2` 로 남긴다.
6. **전달한다**: JPG(품질 92)로 바꿔 보낸다. 과정 애니메이션은 `--stages 폴더` 로 단계 그림을 뽑고 `references/animation.md` 를 따른다.

## 화풍 83가지

모듈 = `lib/<모듈>.py` = `references/styles/<모듈>.md`

| 화풍 | 모듈 | 예제 |
|---|---|---|
| 수묵화 | `inkpaint` | `bawansiqian`, `moon_river` |
| 수채화 | `watercolor` | `watercolor_autumn`, `watercolor_washes` |
| 종이 오리기 콜라주 | `papercut` | `papercut_balloons` |
| 한국 색연필 | `colorpencil` | `colorpencil_dessert` |
| 일본 애니메이션 | `anime` | `anime_summer` |
| 에디토리얼 손그림(리소) | `editorial` | `editorial_ideas` |
| 유화(두껍게 바르기) | `oilpaint` | `oil_wheatfield` |
| 우키요에 목판화 | `ukiyoe` | `ukiyoe_fuji` |
| 픽셀 아트 | `pixelart` | `pixel_rainy_cafe` |
| 점토 스톱모션 | `clay` | `clay_lighthouse` |
| 시아노타입(푸른 감광 사진) | `cyanotype` | `cyanotype_botanicals` |
| 십자수 | `stitch` | `stitch_sampler` |
| 복고 계기판 | `panel` | `panel_radio` |
| 스티커·영수증 콜라주 | `sticker` | `sticker_market` |
| 실험 노트·스티커 | `notebook` | `notebook_brewing` |
| 칠판 판서 | `chalk` | `chalk_lesson` |
| 사이버펑크 | `cyberpunk` | `cyberpunk_neon_street` |
| 카툰(프레임 손그림) | `cartoon` | `cartoon_toaster` |
| 등각 2.5D | `isometric` | `isometric_weather_island` |
| 한붓그리기 선화 | `lineart` | `lineart_paper_plane` |
| 부드러운 3D | `soft3d` | `soft3d_rise` |
| 형태 변형 애니메이션 | `morph` | `morph_water_cycle` |
| 신문 콜라주 | `newscollage` | `newscollage_curiosity` |
| 글라스모피즘(오로라) | `aurora` | `aurora_morning` |
| 바우하우스 기하 | `bauhaus` | `bauhaus_form_colour` |
| 신스웨이브 | `synthwave` | `synthwave_coastline` |
| 펄러비즈 | `perler` | `perler_strawberry_coaster` |
| 암각화 | `petroglyph` | `petroglyph_migration` |
| 고대 이집트 무덤 벽화 | `tomb` | `tomb_harvest` |
| 로마 모자이크 | `mosaic` | `mosaic_harbor` |
| 스테인드글라스 | `stainedglass` | `stainedglass_seasons` |
| 금박 필사본 | `illuminated` | `illuminated_starchart` |
| 다빈치 노트 | `codex` | `codex_ornithopter` |
| 실루엣 초상 | `silhouette` | `silhouette_family` |
| 활판 인쇄 포스터 | `letterpress` | `letterpress_circus` |
| 소련 구성주의 | `constructivism` | `constructivism_radio` |
| 아르데코 | `artdeco` | `artdeco_express` |
| 황금기 만화 표지 | `comic` | `comic_rocket` |
| 팝아트 실크스크린 | `popart` | `popart_cat_moods` |
| 아스키 아트(라인 프린터) | `lineprinter` | `lineprinter_launch` |
| 로우폴리 | `lowpoly` | `lowpoly_canyon` |
| 스텐실 그래피티 | `stencil` | `stencil_kite` |
| 자수 패치 | `patch` | `patch_camping` |
| 청사진 도면 | `blueprint` | `blueprint_lighthouse` |
| 어린이 크레용화 | `crayon` | `crayon_picnic` |
| 녹색 CRT 터미널 | `crt` | `crt_weather` |
| 열화상 | `thermal` | `thermal_kitchen` |
| 델프트 블루 타일 | `delft` | `delft_canal` |
| 동굴 벽화 | `cave` | `cave_hunt` |
| 1비트 초기 그림판 | `macpaint` | `macpaint_garden` |
| 그리스 흑회식 도기 | `blackfigure` | `blackfigure_games` |
| 연필 소묘 | `graphite` | `graphite_bicycle` |
| 엑스레이 | `xray` | `xray_luggage` |
| 1930년대 흑백 고무호스 애니 | `rubberhose` | `rubberhose_morning` |
| 흑백 리놀륨 판화 | `linocut` | `linocut_snowy_village` |
| VHS 홈비디오 | `vhs` | `vhs_birthday` |
| 플랫 벡터 | `flatvector` | `flatvector_night_camp` |
| 그림책 캐릭터 애니메이션 | `storybook` | `storybook_acorn` |
| 볼펜 낙서 | `ballpoint` | `ballpoint_board_game` |
| 트레이싱지 겹치기 | `overlay` | `overlay_city_map` |
| 파스텔 UI | `pastelui` | `pastelui_packing` |
| 시험지 채점 | `grading` | `grading_math_quiz` |
| 그림자 인형극 | `shadowpuppet` | `shadowpuppet_cuju` |
| 펜과 담채 | `penwash` | `penwash_neighbours` |
| 복고 과슈 초상 | `gouache` | `gouache_rainy_day` |
| 블루 그림책 | `bluebook` | `bluebook_shared_umbrella` |
| 강남 원림(중국 정원) | `jiangnan` | `jiangnan_spring_water` |
| 드라이브러시 색면 | `drybrush` | `drybrush_noodle_counter` |
| 황혼 미니어처 그림책 | `twilight` | `twilight_paper_kite` |
| 해칭 야경 | `nocturne` | `nocturne_lava_sea` |
| 노트 앱 화면(Obsidian UI) | `obsidianui` | `obsidianui_reading_notes` |
| 화이트보드 카드 | `canvasboard` | `canvasboard_moving_plan` |
| Flexoki 지면 도해 | `flexoki` | `flexoki_pour_over` |
| 따뜻한 색연필 그림책 | `pencilbook` | `pencilbook_tortoise_crossing` |
| 알록달록 마을 | `colortown` | `colortown_festival_steps` |
| 파스텔 인물 소품 | `pastelvignette` | `pastelvignette_marmalade_scarf` |
| 시적인 핼러윈 | `poetichalloween` | `poetichalloween_ghost_jar` |
| 오일파스텔 초상 | `oilpastel` | `oilpastel_warm_cup` |
| 스케치북 낙서 | `sketchbook` | `sketchbook_reading_hour`, `sketchbook_kite_day` |
| 일본풍 플랫 소품 삽화 | `spotillo` | `spotillo_rainy_saturday` |
| 입자 질감 그림책 | `grainbook` | `grainbook_snow_walk`, `grainbook_duck_pond` |
| 몽환 언덕(배경화면) | `dreamhills` | `dreamhills_long_walk` |
| 여름 햇살 초록 | `sunlitgreen` | `sunlitgreen_window_seat`, `sunlitgreen_stream_steps` |

## 출처

[cloveric/claude-drawing-skill](https://github.com/cloveric/claude-drawing-skill) (MIT, `LICENSE`), 커밋 `6af36dc`. `lib/`·`examples/` 코드는 원본 그대로다. 원본 `SKILL.md`(740KB)는 한 번에 읽기에 너무 커서 화풍별 문서로 나눴고, 완성 그림·GIF(약 150MB)는 뺐다. 원본 크기 그림은 원본 저장소에서 본다.
