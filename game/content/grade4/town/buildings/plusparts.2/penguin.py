"""A penguin who likes it cold."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x, y = -2.05, -1.46
    k.ball("navy", x, y, .44, .42, 1.15)
    k.ball("white", x, y - .18, .37, .3, 1.3)
    k.ball("navy", x, y - .05, .86, .34)
    for side in (-.16, .16):
        k.ball("white", x + side, y - .33, .92, .12)
        k.ball("black", x + side, y - .45, .92, .07)
        k.box("orange", x + side * 1.6, y - .42, 0, .28, .4, .14)
    k.box("orange", x, y - .44, .72, .26, .2, .14)
