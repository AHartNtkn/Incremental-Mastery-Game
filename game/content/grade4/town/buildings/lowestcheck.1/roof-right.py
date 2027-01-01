"""A saw-toothed mill roof with its little windows, at the back right of the deck."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    s, top, y = 1, B["TOP"], 4.55
    k.box("teal", s * 3.9, y, top, 2.0, .4, 1.3)
    k.box("cream", s * 3.9, y - .05, top + 1.25, 2.1, .5, .14)
    for x0 in (2.9, 3.9):
        x = -x0 - 1.0 if s < 0 else x0
        B["tooth"](k, "red", (x, top + 1.39), (x + 1.0, top + 1.39), (x, top + 3.0), y, .4)
        k.box("window", x + .3, y - .08, top + 1.65, .34, .1, .55)
