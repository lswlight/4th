"""한글 글꼴·채널 색 도우미. 장면 파일 첫 줄에 `from kr import *` (manim 도 함께 불러온다)."""
import os
import manimpango
from manim import *

_F = os.environ.get('SV_FONTS') or os.path.expanduser('~/.cache/slide-video/fonts')
for _w in (500, 700, 900):
    manimpango.register_font(f'{_F}/NotoSansKR-{_w}.ttf')
NAVY, GOLD, RED_, GREEN_, ORANGE_, BLUE_ = '#14213D', '#F2C45A', '#EB6E5F', '#8CD296', '#E8A867', '#5C8FD6'
config.background_color = NAVY       # alpha 모드에서는 무시되고 투명해진다
if os.environ.get('KR_TALL'):            # 쇼츠: 가로 9칸 × 세로 16칸
    config.frame_width, config.frame_height = 9, 16

def T(s, size=40, color=WHITE, weight='HEAVY'):
    """한글 글자. weight: MEDIUM / BOLD / HEAVY (manim 에 BLACK 은 없다)."""
    return Text(s, font='Noto Sans KR', weight=weight, font_size=size, color=color)

def counter(tracker, fmt='{:,}만 원', size=96, color=GOLD, at=ORIGIN):
    """ValueTracker 에 맞춰 세어 올라가는 숫자."""
    return always_redraw(lambda: T(fmt.format(int(round(tracker.get_value()))), size, color).move_to(at))
