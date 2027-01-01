# pipeline: 받아쓰기, 문장 자르기, 입 모양(립싱크), 오려내기

한 줄 요약: **1번 저장소의 실제 제작 코드를, 작업 폴더를 직접 알려 주면 어디서나 돌게 고친 복사본입니다.** 원본(1번 저장소)은 그대로 두었습니다. 모두 무료입니다.

## 순서

```bash
P=~/irados/4th/shared-toolkit/pipeline

# 1) 숨소리 지우기 (numpy만)
python3 $P/breath_clean.py 녹음폴더 녹음_깨끗

# 2) 긴 녹음을 원고 문장마다 자르기 (numpy만)
python3 $P/split_lines.py 녹음_깨끗/01.wav 원고.txt 문장

# 3) 받아쓰기로 원고와 대조, 낱말 시각 (faster-whisper)
python3 $P/stt_check.py 문장

# 민이 1.1배 속도는 자른 뒤 문장마다 한 번
bash ~/irados/4th/shared-toolkit/tools/voice_tools.sh speed 문장/001.wav 문장_빠르게/001.wav

# 4) 얼굴 점 (MediaPipe)
python3 $P/face_points.py face_landmarker.task 민이_재킷_v1.png

# 5) 입 모양 만들기 (LatentSync 1.5, 느림)
python3 $P/lipsync_photo.py --ls-src LatentSync --unet latentsync_unet.pt --vae vae --whisper whisper-tiny \
    민이_재킷_v1.png 민이_재킷_v1.npy 문장_빠르게/001.wav 입/001

# 6) 사진에 되붙여 말하는 영상 (numpy, Pillow, ffmpeg)
python3 $P/lipsync_paste.py 민이_재킷_v1.png 입/001 LatentSync 문장_빠르게/001.wav 민이_001.mp4

# 7) 배경에서 오려내기 (BiRefNet ONNX)
python3 $P/cutout.py birefnet.onnx 민이_재킷_v1.png
```

## 파일마다

| 파일 | 하는 일 | 필요한 것 | 이 폴더에서 시험 | 원본(1번 저장소) |
|---|---|---|---|---|
| `breath_clean.py` | 문장 사이 숨소리만 지움 | numpy | 통과 | `episodes/공공기관이전_티어표/조립/숨소리지우기.py` |
| `split_lines.py` | 긴 녹음을 원고 문장마다 자름, `lines.json` | numpy | 통과 | `…/조립/전체/cut.py` |
| `stt_check.py` | 받아쓰기로 원고와 대조, `words.json` | faster-whisper | 도움말만(패키지 없음) | `…/조립/전체/chk.py` |
| `face_points.py` | 얼굴 점 478개 | mediapipe, opencv-python, 모델 `face_landmarker.task` | 도움말만 | `…/조립/전체/lm.py` |
| `lipsync_photo.py` | 사진 한 장에 입 모양(256칸 얼굴 그림들) | torch, diffusers, transformers, omegaconf, LatentSync 코드와 모델 | 도움말만 | `…/조립/전체/lip.py` |
| `lipsync_paste.py` | 입 모양을 사진에 되붙여 mp4 | numpy, Pillow, ffmpeg | 통과(시험 그림으로) | `…/조립/전체/host.py` 일부 |
| `cutout.py` | 사람 오려내기, 투명 배경 png | onnxruntime, opencv-python, BiRefNet ONNX | 도움말만 | `…/조립/전체/matte.py` |
| `_wav.py` | wav 읽기, 쓰기, 16kHz 바꾸기 | numpy | | |

"도움말만"은 이 환경에 무거운 패키지와 모델이 없어 실제 입 모양까지는 돌려 보지 못했다는 뜻입니다. 코드는 원본과 같은 계산을 하고, 바뀐 것은 파일 자리를 인자로 받는 것, 소리를 어떤 샘플 수든 16kHz로 바꾸는 것뿐입니다.

## 아직 복사하지 않은 것

- 움직이는 영상에 입 얹기(`episodes/사이버캡_택시/화면/립싱크_새도구.py`, `입모양_영상.py`), 눈 깜빡임(`눈깜빡임.py`), 입 맞는 정도 재기(`립싱크_점검.py`): 한 편에 맞춘 값이 많아 원본을 보고 씁니다.
- 모션그래픽(HyperFrames, manim, bang-motion, shotcraft)은 4번 저장소 `skills/` 에 설치 스크립트까지 있어 그대로 씁니다.

## 지킬 것

- 정면을 보는 사진만 씁니다(옆얼굴은 말과 따로 놀아 보임).
- 말이 끝나면 웃는 입으로 돌아가지 않게, 원래 사진이 편하게 다문 입이어야 합니다.
- 녹음, 민이 사진, 모델 파일은 저장소에 올리지 않습니다. 올리기 전 `python3 ../tools/secret_check.py .`
