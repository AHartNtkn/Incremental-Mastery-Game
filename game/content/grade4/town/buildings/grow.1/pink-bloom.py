"""The great flower at the top of the stem."""
import math
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    top = P["TOP"]
    z = top + 1.7
    k.cyl("leaf", 0, .55, top + .8, .22, z - top - .8)
    for i in range(10):
        a = i * math.tau / 10
        k.ball("pink", .9 * math.cos(a), .9, z + .9 * math.sin(a), .42)
    k.disc("yellow", 0, .25, z, .72, .4)
    k.disc("orange", 0, .18, z, .34, .1)
