"""A room on the right with a fairground organ's pipes."""
import math
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("teal", 3.85, .55, 0, 1.86, .4, 1.9)
    k.box("cream", 3.85, .5, 0, 1.9, .45, .14)
    k.box("cream", 3.85, .45, 1.84, 1.9, .42, .14)
    k.box("darkwood", 3.8, .45, .2, 1.55, .12, .5)
    for i, h in enumerate((.7, 1.0, 1.2, 1.0, .7)):
        x = 3.24 + .28 * i
        k.box("brass" if i % 2 else "yellow", x, .42, .7, .22, .14, h)
        k.box("black", x, .39, .84, .1, .06, .12)
