"""Rain boots and slippers in the right window."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = 2.35
    k.box("darkwood", x, -.16, 1.3, 1.6, .03, .14, no_shadow=True)        # the shelf
    for dx, m in ((-.45, "yellow"), (.05, "yellow")):                      # a pair of rain boots
        k.box(m, x + dx - .05, -.18, .68, .3, .03, .62, no_shadow=True)
        k.box(m, x + dx + .08, -.18, .68, .45, .03, .24, no_shadow=True)
    k.box("red", x + .55, -.18, .68, .35, .03, .2, no_shadow=True)
    for dx, m in ((-.35, "pink"), (.35, "purple")):                        # slippers with bobbles
        k.box(m, x + dx, -.18, 1.45, .55, .03, .22, no_shadow=True)
        k.ball("cream", x + dx + .12, -.2, 1.72, .14, no_shadow=True)
