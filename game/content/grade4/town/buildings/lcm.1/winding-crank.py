"""A great sharpener crank in the yard, for winding the clock."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    x, y = 4.2, -1.45
    k.cyl("metal", x, y, 0, .5, .22)
    k.cyl("metal", x, y, .22, .2, .9)
    k.leaning("metal", x, 1.05, x + .45, 1.75, y - .15, .26, .26)
    k.ball("red", x + .48, y - .15, 1.85, .3)
    k.disc("brass", x, y - .25, 1.05, .34, .2)
