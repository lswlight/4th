#!/usr/bin/env python3
"""말하는 영상에서 원래 사진과 달라진 곳이 얼굴 아래쪽(입 둘레)뿐인지 잰다. 눈, 이마, 머리, 몸, 옷, 배경이 바뀌면 안 된다. (무료: numpy, Pillow, ffmpeg)

사용: python3 lipsync_check.py <원래 사진.png> <결과.mp4> <입모양 폴더>
  <입모양 폴더>: lipsync_photo.py 가 만든 폴더(m.npy 가 있어야 함).
  영상에서 원래 사진과 밝기 차가 12 넘는 곳을 모두 모아 테두리 상자를 만들고,
  그 상자가 얼굴 자리 안에 있고 얼굴 자리의 위쪽 30%(눈, 눈썹, 이마)에 닿지 않으면 '통과', 아니면 '확인 필요'(끝 코드 1).
"""
import subprocess, sys, tempfile, glob, os
import numpy as np
from PIL import Image


def main():
    if len(sys.argv) != 4:
        print(__doc__); sys.exit(2)
    src = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(np.int16); H, W = src.shape[:2]
    m = np.load(os.path.join(sys.argv[3], "m.npy")); M, o = m[:, :2], m[:, 2]
    cs = np.array([[0, 0], [256, 0], [0, 256], [256, 256]]) @ M.T + o
    fx0, fy0 = cs.min(0); fx1, fy1 = cs.max(0)
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[2], "-vf", "fps=5", f"{t}/%04d.png"], check=True)
        ch = np.zeros((H, W), bool)
        for f in sorted(glob.glob(t + "/*.png")):
            fr = np.asarray(Image.open(f).convert("RGB").resize((W, H))).astype(np.int16)
            ch |= np.abs(fr - src).max(2) > 12
    print(f"얼굴 자리: x {fx0:.0f}~{fx1:.0f}, y {fy0:.0f}~{fy1:.0f}")
    if not ch.any():
        print("달라진 곳 없음 (입이 안 움직였을 수 있음)"); return
    ys, xs = np.where(ch); x0, y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max()
    inside = x0 >= fx0 - 4 and x1 <= fx1 + 4 and y1 <= fy1 + 4
    low = y0 >= fy0 + 0.3 * (fy1 - fy0)
    ok = inside and low
    print(f"달라진 곳: x {x0}~{x1}, y {y0}~{y1}, 얼굴 밖 변화 {'없음' if inside else '있음'}, 눈, 눈썹 변화 {'없음' if low else '있음'} → {'통과' if ok else '확인 필요'}")
    if not ok:
        print("입 둘레 밖이 바뀌었습니다. 얼굴 점(.npy)이 이 사진에서 만든 것인지, 정면 사진인지 확인하세요."); sys.exit(1)


if __name__ == "__main__":
    main()
