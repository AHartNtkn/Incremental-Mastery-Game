"""The loft painted white, with a red arch round the door the noughts come out of."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x, sill, top = B["LOFT"], B["SILL"], B["TOP"]
    k.box("cream", x, -.04, 0, 2.2, .04, top)
    # the arch
    k.box("red", x, -.07, sill, 2.08, .04, 1.4)
    k.disc("red", x, -.07, sill + 1.4, .95, .04)
    k.box("black", x, -.1, sill, 1.6, .04, 1.4)
    k.disc("black", x, -.1, sill + 1.4, .74, .04)
    k.box("red", x, -.14, sill - .2, 2.2, .1, .3)
    # the window below, with shutters
    k.window(x, -.04, 1.0, 1.0, 1.15)
    for side in (-1, 1):
        k.box("red", x + side * .82, -.14, .9, .34, .08, 1.35)
