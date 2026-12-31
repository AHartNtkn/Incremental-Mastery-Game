"""A tall black street lamp at each end of the shop."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x in (-4.3, 4.3):
        k.cyl("black", x, -.7, 0, .3, .25)
        k.cyl("black", x, -.7, 0, .14, 2.6)
        k.cyl("brass", x, -.7, 2.55, .34, .15)
        k.ball("lamp", x, -.7, 3.05, .42)
        k.cone("black", x, -.7, 3.35, .42, .05, .35)
