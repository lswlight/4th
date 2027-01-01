#!/usr/bin/env python3
"""lipsync_photo.py 가 만든 입 모양(256x256 얼굴)을 원래 사진에 되붙여 말하는 영상을 만든다. (무료: numpy, Pillow, ffmpeg)

사용: python3 lipsync_paste.py <사진.png> <입모양 폴더> <LatentSync 코드 폴더> <문장.wav> <결과.mp4> [--tail 0.5]
  <입모양 폴더>: 000.png ..., src.png, m.npy 가 든 폴더
  LatentSync 코드 폴더의 latentsync/utils/mask.png 로 입 둘레만 부드럽게 섞는다.
  --tail: 말이 끝난 뒤 다문 입(원래 사진)으로 더 보여 줄 초(기본 0.5)
  영상은 초당 25장, 사진 크기 그대로, 소리 포함.
  눈 깜빡임, 배경 바꾸기는 1번 저장소 episodes/공공기관이전_티어표/조립/전체/host.py 를 참고한다.
원본: 같은 host.py 의 되붙이는 부분(cv2 없이 다시 씀)
"""
import glob, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageFilter


def main():
    tail = 0.5
    if "--tail" in sys.argv:
        i = sys.argv.index("--tail"); tail = float(sys.argv[i + 1]); del sys.argv[i:i + 2]
    if len(sys.argv) != 6:
        print(__doc__); sys.exit(2)
    photo, d, ls_src, audio, out = sys.argv[1:6]
    src = Image.open(photo).convert("RGB"); W, H = src.size; base = np.asarray(src).astype(np.float32)
    m = np.load(os.path.join(d, "m.npy")); M, o = m[:, :2], m[:, 2]
    Mi = np.linalg.inv(M); oi = -Mi @ o  # 사진 좌표 → 얼굴 좌표
    data = (Mi[0, 0], Mi[0, 1], oi[0], Mi[1, 0], Mi[1, 1], oi[1])
    mk = Image.open(os.path.join(ls_src, "latentsync/utils/mask.png")).convert("L").resize((256, 256), Image.BOX)
    soft = Image.eval(mk, lambda v: 255 - v).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(6))
    SM = np.asarray(soft.transform((W, H), Image.AFFINE, data, Image.BICUBIC)).astype(np.float32)[..., None] / 255.
    frames = sorted(glob.glob(os.path.join(d, "[0-9][0-9][0-9].png")))
    if not frames:
        raise SystemExit("입 모양 그림(000.png ...)이 없습니다. lipsync_photo.py 를 먼저 돌리세요.")
    g = np.asarray(Image.open(os.path.join(d, "src.png")).convert("RGB")).astype(np.float32)
    # 만든 얼굴 색이 원래 볼 색과 조금 다르면 맞춘다
    dif = np.mean([(g - np.asarray(Image.open(f).convert("RGB")).astype(np.float32))[60:110, 60:200].mean((0, 1)) for f in frames[::5]], 0)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", audio],
                               capture_output=True, text=True).stdout.strip() or 0)
    total = max(len(frames), int(round((dur + tail) * 25)))
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(total):
            if i < len(frames):
                f = np.clip(np.asarray(Image.open(frames[i]).convert("RGB")).astype(np.float32) + dif, 0, 255).astype(np.uint8)
                face = np.asarray(Image.fromarray(f).transform((W, H), Image.AFFINE, data, Image.BICUBIC)).astype(np.float32)
                img = base * (1 - SM) + face * SM
            else:
                img = base
            Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(os.path.join(tmp, f"{i:05d}.png"))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "25", "-i", os.path.join(tmp, "%05d.png"), "-i", audio,
                        "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-t", f"{total / 25:.3f}", out], check=True)
    print(f"완성: {out} ({total}장, {total / 25:.2f}초). 정면이 아닌 곳, 입 둘레 번짐을 확대해서 보세요.")


if __name__ == "__main__":
    main()
