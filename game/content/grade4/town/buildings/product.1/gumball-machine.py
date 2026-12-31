"""A gumball machine beside the path."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x, y = 2.1, -1.42
    k.cyl("red", x, y, 0, .42, .2)
    k.cyl("red", x, y, .2, .18, .35)
    k.ball("glass", x, y, .8, .43)
    for m, dx, z in (("red", -.22, .68), ("yellow", .18, .64), ("green", -.02, .86), ("blue", .24, .94), ("pink", -.2, .98)):
        k.ball(m, x + dx, y - .45, z, .13, no_shadow=True)
    k.cyl("red", x, y, 1.12, .22, .12)
