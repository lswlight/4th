# 보기: 월급이 나뉘는 3D 막대 (가상 숫자)
from kit import *
start(frames=60)
camera({1: (-4, -13, 3.4), 60: (2.5, -12, 4.6)}, at=(0, 0, 1.7))
light((-6, -7, 8), 900, 5); light((7, -4, 5), 400, 3)
for i, (name, won, rgb) in enumerate([('세금', 40, (.8, .12, .1)), ('월세', 70, (.9, .45, .05)), ('생활비', 120, (.08, .3, .8)), ('남는 돈', 70, (.1, .6, .2))]):
    x = (i - 1.5) * 2.5; h = won / 32; o = box((x, 0, .1), (1.5, 1.5, .1), mat(rgb, .3))
    key(o, 1 + i * 6, scale=(1.5, 1.5, .06), location=(x, 0, .03)); key(o, 20 + i * 6, scale=(1.5, 1.5, h), location=(x, 0, h / 2))
    text(name, (x, -2.1, .1), .72)
    t = text(f'{won}만', (x, 0, .5), .8); key(t, 1 + i * 6, location=(x, -.3, .3)); key(t, 20 + i * 6, location=(x, -.3, h + .35))
finish()
