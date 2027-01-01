"""A rainbow pinwheel inside the bend, which every passing marble sets spinning."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = 4.02
    mid = (B["UPPER"][1][1] + B["LOWER"][1][1]) / 2
    for i, mat in enumerate(("red", "yellow", "green", "white") * 2):
        a, b = i * math.pi / 4, (i + 1) * math.pi / 4
        for t in (.25, .5, .75):
            c = a + (b - a) * t
            B["stroke"](k, mat, [(x, mid), (x + .58 * math.cos(c), mid + .72 * math.sin(c))], .24, y=-1.2)
    k.ball("navy", x, -1.5, mid + 1.5, .2, no_shadow=True)
