"""The plain rim of the glass turns to gold, with lights all round."""
import math
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    cx, cz, r = P["CX"], P["CZ"], P["R"]
    P["oval"](k, "cheese", cx, -.87, cz, r, r * 10 / 7, .1)
    for i in range(10):
        a = 2 * math.pi * (i + .5) / 10
        k.disc("white", cx + (r - .21) * math.cos(a), -1.05, cz + (r - .21) * 10 / 7 * math.sin(a), .16, .16, no_shadow=True)
