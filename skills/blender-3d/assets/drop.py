# 보기: 상자들이 떨어져 부딪치고 쌓이는 장면 (물리 계산)
from kit import *
import random
start(frames=75, floor=None); random.seed(4)
camera({1: (-3, -11, 4.2), 75: (2, -10.5, 4)}, at=(0, 0, 1), lens=38)
light((-6, -6, 8), 900, 5); light((6, -4, 6), 450, 3)
physics(box((0, 0, -.5), (400, 400, 1), mat((.02, .035, .09), .6)), moving=False)
C = [(.8, .12, .1), (.9, .45, .05), (.08, .3, .8), (.1, .6, .2)]
for i in range(18):
    o = box((random.uniform(-1.1, 1.1), random.uniform(-.8, .8), 2 + i * .75), [random.uniform(.55, .95) for _ in range(3)], mat(C[i % 4], .35))
    o.rotation_euler = [random.uniform(0, 3) for _ in range(3)]; physics(o)
bake(); finish()
