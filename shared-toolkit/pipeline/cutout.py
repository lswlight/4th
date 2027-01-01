#!/usr/bin/env python3
"""민이처럼 단색 배경 앞에 선 사람을 오려낸다. (무료, BiRefNet ONNX)

사용: python3 cutout.py <BiRefNet 모델.onnx> <사진.png> [사진2.png ...]
  사진마다 <이름>_alpha.png (흰색=사람)와 <이름>_cut.png (배경이 투명한 사진)를 만든다.
  머리카락 끝, 옷 가장자리는 크게 확대해서 확인한다.
모델: BiRefNet ONNX 판(MIT). 입력 1024x1024 판을 쓴다.
필요: pip install onnxruntime opencv-python numpy
원본: 1번 저장소 episodes/공공기관이전_티어표/조립/전체/matte.py
"""
import os, sys
import numpy as np


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    import cv2, onnxruntime as ort
    o = ort.SessionOptions(); o.intra_op_num_threads = 3; o.enable_cpu_mem_arena = False; o.enable_mem_pattern = False
    o.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_BASIC
    s = ort.InferenceSession(sys.argv[1], o); n = s.get_inputs()[0].name
    for p in sys.argv[2:]:
        im = cv2.imread(p)
        x = cv2.resize(im, (1024, 1024))[:, :, ::-1] / 255.
        x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype(np.float32)
        y = s.run(None, {n: x})[-1][0, 0]
        y = 1 / (1 + np.exp(-y)) if y.min() < 0 or y.max() > 1.001 else y
        a = cv2.resize(y, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_CUBIC).clip(0, 1)
        b = os.path.splitext(p)[0]
        cv2.imwrite(b + "_alpha.png", (a * 255).astype(np.uint8))
        cv2.imwrite(b + "_cut.png", np.dstack([im, (a * 255).astype(np.uint8)]))
        print(os.path.basename(p), "사람 비율", round(float(a.mean()), 3))


if __name__ == "__main__":
    main()
