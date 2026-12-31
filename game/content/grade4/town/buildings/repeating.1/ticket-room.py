"""A ticket window in a new room on the left."""
import math
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("teal", -3.85, .55, 0, 1.86, .4, 1.9)
    k.box("cream", -3.85, .5, 0, 1.9, .45, .14)
    k.box("cream", -3.85, .45, 1.84, 1.9, .42, .14)
    k.box("cream", -3.8, .48, .72, 1.3, .1, 1.0)
    k.box("navy", -3.8, .43, .8, 1.1, .08, .84)
    k.box("brass", -3.8, .2, .66, 1.5, .3, .16)
    k.box("yellow", -3.8, .38, .95, .6, .08, .4)
    for i in range(5):
        k.box("red" if i % 2 == 0 else "white", -4.52 + .36 * i, .3, 1.66, .36, .2, .3)
