#!/usr/bin/env python3
"""사진 속 얼굴 점(478개)을 찾아 .npy 로 저장한다. 입 모양, 눈 깜빡임에 쓴다. (무료, MediaPipe)

사용: python3 face_points.py <얼굴 점 모델 face_landmarker.task> <사진.png> [사진2.png ...]
  사진마다 같은 자리에 <이름>.npy (점 478개 x,y,z 픽셀 좌표)를 만든다.
  얼굴이 작으면 사진 오른쪽 위, 왼쪽 위를 잘라 다시 찾는다. 얼굴이 둘이면 그림 왼쪽 얼굴을 쓴다.
모델: MediaPipe 공식 face_landmarker.task (Apache-2.0, MediaPipe 설명서의 "Face landmarker" 모델 받기).
필요: pip install mediapipe opencv-python numpy
원본: 1번 저장소 episodes/공공기관이전_티어표/조립/전체/lm.py
"""
import os, sys
import numpy as np


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    import cv2, mediapipe as mp
    from mediapipe.tasks import python as P
    from mediapipe.tasks.python import vision as V
    L = V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(
        base_options=P.BaseOptions(model_asset_path=sys.argv[1]), num_faces=2, min_face_detection_confidence=.3))
    for f in sys.argv[2:]:
        im = cv2.imread(f)[:, :, ::-1]; h, w = im.shape[:2]
        tries = [(0, 0, w, h), (w // 2, 0, w, int(h * .75)), (0, 0, w // 2, int(h * .75)), (int(w * .6), 0, w, int(h * .5))]
        for x0, y0, x1, y1 in tries:
            r = L.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(im[y0:y1, x0:x1])))
            if r.face_landmarks:
                p = min(r.face_landmarks, key=lambda q: q[1].x)
                v = np.array([(a.x * (x1 - x0) + x0, a.y * (y1 - y0) + y0, a.z * (x1 - x0)) for a in p])
                np.save(os.path.splitext(f)[0] + ".npy", v)
                print(os.path.basename(f), "찾음: 눈, 코, 턱 =", v[[33, 263, 1, 152], :2].round().tolist())
                break
        else:
            print(os.path.basename(f), "못 찾음 (얼굴이 너무 옆을 보거나 작음)")


if __name__ == "__main__":
    main()
