"""The parallelogram room, whose block has come tumbling down its steps."""
import math
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x = s["WING"]
    k.box("blue", x, 0, 0, 2.4, 2.0, 3.9)
    s["rounded"](k, "red", x, 3.9, 2.4, .7, -.2, 2.0)
    k.box("cream", x, -.24, 3.9, 2.4, .08, .2)
    z = s["WING_Z"]
    s["slot"](k, "parallelogram", x, z, rim="green", rs=.9, s=.74)
    # the steps it tumbles down
    for i, h in enumerate((1.2, .8, .4)):
        front = -.65 - i * .55
        k.box("blue", x, front, 0, 1.8, .55, h - .14)
        k.box("cream", x, front - .02, h - .18, 2.0, .59, .18)
    # the block that rode them down, still on its ear
    turn = math.radians(-14)
    mid = (x + .15, .9)
    pts = [(mid[0] + (a - mid[0]) * math.cos(turn) - (b - mid[1]) * math.sin(turn), mid[1] + (a - mid[0]) * math.sin(turn) + (b - mid[1]) * math.cos(turn))
           for a, b in s["shape"]("parallelogram", *mid, .66)]
    s["prism"](k, "orange", pts, -1.85, -1.4, colour="#ffa850")
    s["face"](k, x + .15, -1.85, .9)
