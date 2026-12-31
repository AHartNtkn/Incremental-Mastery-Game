"""Wide shop windows with stripy shades and flower boxes."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
shape, flat, round_ = B["shape"], B["flat"], B["round_"]


def draw(k):
    for x in (-2.05, 2.05):
        k.window(x, -.06, .9, 1.45, 1.1)
        k.awning(x, -.1, 2.35, 1.7, a="red", b="white", d=.45)
        k.box("darkwood", x, -.45, .85, 1.7, .3, .22)
        for i in range(4):
            k.ball("leaf", x - .6 + i * .4, -.36, 1.15, .2)
            k.ball("pink" if i % 2 else "yellow", x - .6 + i * .4, -.55, 1.15, .15)
