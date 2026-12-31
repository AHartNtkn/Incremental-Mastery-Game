"""Coloured block stairs up the side of the hundreds tower."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for i in range(3):
        x, h = -4.79 + .355 * i, .65 * (i + 1)
        k.box("redblock", x, -.7, 0, .355, .8, h)
        k.box("cream", x, -.74, h - .16, .355, .88, .16)
