"""A round tower on the right under a pointed sugar roof."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = 2.75
    k.cyl("ham", x, .75, 0, .75, 2.2)
    k.cyl("white", x, .75, 2.2, .86, .18)
    k.cone("red", x, .75, 2.38, .82, .05, 1.15)
    k.ball("yellow", x, .75, 3.6, .2)
    k.window(x, 0, .8, .55, .8)
