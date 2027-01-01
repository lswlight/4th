# 08. 립싱크(입 모양 맞추기)를 그래픽카드 없이 무료로 돌리기

한 줄 요약: **민이 기준 사진 한 장 + 문장 녹음 하나 → LatentSync 1.5로 입 둘레만 새로 그려 사진에 되붙인다.** 얼굴 위쪽, 머리, 몸, 옷, 배경은 원래 사진 픽셀을 그대로 쓰므로 바뀌지 않습니다. 모든 도구와 모델은 무료입니다(크레딧 0).

## 1. 필요한 모델과 공식 받는 곳 (2027-01-01 공식 페이지에서 확인)

| 쓰임 | 모델 | 공식 받는 곳 | 크기 | 라이선스 |
|---|---|---|---|---|
| 입 모양 코드 | LatentSync | github.com/bytedance/LatentSync (확인한 판 a229c39) | 작음 | Apache-2.0 |
| 입 모양 모델 | LatentSync **1.5** `latentsync_unet.pt` | huggingface.co/ByteDance/LatentSync-1.5 | 5.07GB | openrail++ |
| 그림 압축기(VAE) | `stabilityai/sd-vae-ft-mse` (config.json, diffusion_pytorch_model.safetensors) | huggingface.co/stabilityai/sd-vae-ft-mse | 335MB | MIT |
| 소리 읽기 | `openai/whisper-tiny` (config.json, model.safetensors, preprocessor_config.json) | huggingface.co/openai/whisper-tiny | 151MB | Apache-2.0 |
| 얼굴 점 | MediaPipe `face_landmarker.task` | huggingface.co/litert-community/MediaPipe-FaceLandmarker (구글 MediaPipe 공식 안내서가 알려 주는 곳) | 3.76MB | Apache-2.0 |
| (선택) 배경 오려내기 | BiRefNet portrait `onnx/model_fp16.onnx` | huggingface.co/onnx-community/BiRefNet-portrait-ONNX (원본 ZhengPeng7/BiRefNet) | 490MB | MIT |

주의할 점
- **1.6이 아니라 1.5**를 씁니다. 1.6은 512 크기용이라 이 코드(256 크기)와 맞지 않고 더 무겁습니다. 공식 설명서와 setup_env.sh 는 1.6을 받게 되어 있으니 그대로 따르지 마세요.
- 공식 LatentSync 는 소리 읽기에 `whisper/tiny.pt`를 쓰지만, 이 도구 모음 코드는 같은 whisper tiny의 transformers 판 폴더를 씁니다.
- openrail++ 는 무료이고 사용료가 없지만 쓰임 제한(불법, 남을 해치는 거짓 내용, 괴롭힘 등 금지)이 있고, 다른 사람에게 모델을 넘길 때 그 제한을 같이 알려야 합니다. 영상에 AI 인물 표시는 유튜브 규칙대로 합니다(guides/04).
- face_landmarker.task 의 SHA-256: `64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff` (설치 스크립트가 확인함)

## 2. 설치 버전

- 파이썬 3.11 (3.10도 됨). LatentSync 공식은 3.10.13.
- `torch==2.5.1` (CPU판: `--index-url https://download.pytorch.org/whl/cpu`)
- 나머지: `install/requirements-lipsync-cpu.txt` (diffusers 0.32.2, transformers 4.48.0, accelerate 0.26.1, einops 0.7.0, omegaconf 2.3.0, numpy 1.26.4, opencv-python 4.9.0.80, onnxruntime 1.21.0, mediapipe 0.10.21 등). LatentSync 공식 고정값을 따르되, mediapipe만 0.10.11 이 파이썬 3.11 에서 안 받아져서 0.10.21 로 바꿨습니다.
- ffmpeg 가 있어야 합니다.
- 컴퓨터: 메모리 16GB 권장, 디스크 10GB 정도.

## 3. 설치와 시험 순서

```bash
cd ~/irados/4th/shared-toolkit
bash install/install_lipsync_cpu.sh ~/irados-lipsync          # 패키지, 코드, 모델 받기
~/irados-lipsync/venv/bin/python examples/lipsync_selftest.py ~/irados-lipsync/LatentSync ~/irados-lipsync/selftest
#   → 가짜 무게로 코드가 끝까지 도는지 먼저 확인(1~2분, 얼굴은 무작위 무늬가 정상). '자체 시험 통과'가 나와야 함
bash examples/lipsync_test.sh ~/irados-lipsync <민이_장면1.png> <장면1_첫문장.wav> 장면1_01
#   → 얼굴 점 찾기 → 입 모양 → 되붙이기 → 얼굴 보존 점검까지 한 번에
```

`lipsync_test.sh` 가 하는 일(따로 돌려도 됨)
1. `pipeline/face_points.py face_landmarker.task 사진.png` → `사진.npy`
2. `pipeline/lipsync_photo.py --ls-src LatentSync --unet latentsync_unet.pt --vae sd-vae-ft-mse --whisper whisper-tiny 사진.png 사진.npy 문장.wav 입/이름 --steps 10 --guidance 2.3`
3. `pipeline/lipsync_paste.py 사진.png 입/이름 LatentSync 문장.wav 이름.mp4`
4. `examples/lipsync_check.py 사진.png 이름.mp4 입/이름` → 달라진 곳이 얼굴 아래쪽뿐이면 '통과'

시간: 16장(0.64초)에 80~125초(CPU 4개, 걸음 10). 7초 문장이면 약 30분. 처음엔 1~2초짜리 짧은 문장으로 시험하세요. 묶음 하나만 다시 만들 때는 `--only 묶음번호`.

## 4. 민이 9개 장면에 쓸 때 (얼굴, 체형 유지)

1. **장면마다 먼저 멈춘 사진 한 장을 만든다.** guides/04 대로 얼굴 `01_민이_캐릭터기준_정산요원_B_v4.png`, 체형 `민이_시장내레이션_카멜숏재킷_v5.png` 두 장을 첨부해 "얼굴, 체형은 똑같이, 옷(또는 배경)만 바꿔"로 만든다. 이 사진을 Lee가 확인한 것만 씁니다.
2. **립싱크는 그 사진 위에서만** 합니다. 입 둘레만 새로 그리므로 얼굴 생김새와 몸은 사진 그대로입니다. 사진을 다시 생성하거나 얼굴을 고치는 단계는 없습니다.
3. 얼굴이 **정면**이고 입이 다물린 사진을 씁니다. 옆얼굴, 고개를 크게 숙인 사진, 손이 입을 가린 사진은 맞지 않습니다.
4. 나레이션은 **문장 하나씩**(pipeline/split_lines.py 로 나눈 001.wav …) 만들고, 민이 목소리는 1.1배속(atempo=1.1) 판을 씁니다.
5. 장면마다 `lipsync_check.py` 가 '통과'여야 합니다. 그리고 입 둘레를 크게 확대해서 이, 입술 색, 번짐을 눈으로 봅니다. 입이 너무 크게 움직이면 `--guidance 2.0`, 너무 작으면 2.5 로 다시 해 봅니다.
6. 원본 사진, 녹음, 결과 영상은 공개 저장소에 올리지 않습니다(guides/05).

## 5. 확인한 것과 확인 못 한 것 (2027-01-01, Claude)

- 확인함: 위 버전으로 파이썬 3.11, CPU 4개, 메모리 15GB 컴퓨터에 설치했고, LatentSync a229c39 코드와 가짜 무게로 `lipsync_photo.py` → `lipsync_paste.py` → `lipsync_check.py` 가 끝까지 돌았습니다(걸음 10에 16장 123초, 최대 메모리 약 5.5GB). 온 화면 밝기를 바꾼 영상은 점검에서 '확인 필요'로 걸렀습니다.
- 확인 못 함: 이 작업 컴퓨터에서 허깅페이스 접속이 막혀 **진짜 모델 파일을 받아 돌려 보지는 못했습니다.** 진짜 모델로 만든 결과는 Lee 편(2026-12-31)의 기록(점수 7.05, 어긋남 0)뿐입니다. `face_points.py`, `cutout.py` 도 모델을 못 받아 실행하지 못했습니다. 처음 한 번은 꼭 짧은 문장으로 결과를 눈으로 확인하세요.
- 확인 못 함: CPU판 torch 주소(download.pytorch.org)에도 이 컴퓨터에서는 접속이 안 돼서, 시험은 일반 torch 2.5.1 로 했습니다(그래픽카드 없이도 돌아감, 다만 설치 크기가 큼).
