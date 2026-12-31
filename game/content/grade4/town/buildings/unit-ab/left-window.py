"""A shelf of little shoes in the left window."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = -2.35
    k.box("darkwood", x, -.16, 1.3, 1.6, .03, .14, no_shadow=True)        # the shelf
    for zz, mats in ((.68, ("red", "yellow")), (1.45, ("green", "red"))):
        for dx, m in zip((-.4, .4), mats):
            k.box(m, x + dx - .14, -.18, zz, .25, .03, .48, no_shadow=True)
            k.box(m, x + dx + .05, -.18, zz, .55, .03, .24, no_shadow=True)
