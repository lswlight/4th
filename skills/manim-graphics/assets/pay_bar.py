"""예제: 금액이 세어 올라가고, 막대가 항목으로 나뉘고, 남는 돈만 강조된다. 숫자는 가상이다."""
from kr import *

TITLE, TOTAL = '월급 300만 원, 어디로 갈까', 300
PARTS = [('세금·보험', 40, RED_), ('월세', 70, ORANGE_), ('생활비', 120, BLUE_), ('남는 돈', 70, GREEN_)]

class Pay(Scene):
    def construct(self):
        assert sum(p[1] for p in PARTS) == TOTAL, '항목 합이 전체와 다르다'
        W = config.frame_width - 2.2; tall = config.frame_height > config.frame_width
        title = T(TITLE, 38 if tall else 50).to_edge(UP, buff=2.4 if tall else .6)
        v = ValueTracker(0); num = counter(v, at=UP * 1.3)
        bar = Rectangle(width=W, height=1.5, fill_color=GOLD, fill_opacity=1, stroke_width=0).shift(DOWN * .8)
        self.play(Write(title), run_time=.8); self.add(num)
        bar.save_state(); bar.stretch(.001, 0, about_edge=LEFT)
        self.play(v.animate.set_value(TOTAL), Restore(bar), run_time=1.4, rate_func=rate_functions.ease_out_cubic)
        x = -W / 2; seg = VGroup()
        for _, a, c in PARTS:
            w = W * a / TOTAL; seg.add(Rectangle(width=w, height=1.5, fill_color=c, fill_opacity=1, stroke_width=0).move_to([x + w / 2, -.8, 0])); x += w
        self.play(FadeIn(seg), run_time=.4); self.remove(bar)
        self.play(seg.animate.arrange(RIGHT, buff=.12).move_to(DOWN * .8), run_time=.5)
        lab = VGroup(*[VGroup(T(n, 24 if tall else 30), T(f'{a}만', 34 if tall else 42, c)).arrange(DOWN, buff=.15).next_to(r, DOWN, buff=.35) for (n, a, c), r in zip(PARTS, seg)])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * .3) for l in lab], lag_ratio=.25), run_time=1)
        self.play(v.animate.set_value(PARTS[-1][1]), seg[:-1].animate.set_opacity(.25), lab[:-1].animate.set_opacity(.35), run_time=1.1)
        self.play(Circumscribe(VGroup(seg[-1], lab[-1]), color=GOLD), run_time=.8); self.wait(.6)
