"""A glass marble lift up the left side, to carry them back to the top."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x, y = -3.98, -.6
    k.box("orange", x - .05, y - .2, 0, 1.1, .5, .8)
    k.box("glass", x, y, .8, .9, .3, 5.6)
    for i, mat in enumerate(("red", "yellow", "green")):
        B["marble"](k, x, 1.3 + i * 1.9, .36, mat, y=-1.0)
    k.box("orange", x - .05, y - .2, 6.4 + .3, 1.1, .5, .6)
