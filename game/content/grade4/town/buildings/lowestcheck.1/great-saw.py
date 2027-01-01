"""The mill's sign: a great round saw on two legs at the back of the deck, saying what both pencils are divided by."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    y, z, r = 4.75, B["TOP"] + 3.2, 1.7
    for x in (-1.0, 1.0):
        k.box("red", x, y + .05, B["TOP"], .4, .2, z - B["TOP"])
    k.disc("metal", 0, y, z, r, .2)
    n = 14
    for i in range(n):
        a, s = i * math.tau / n, math.tau / n
        p = lambda t, q: (q * math.cos(t), z + q * math.sin(t))
        B["tooth"](k, "metal", p(a, r - .1), p(a, r + .36), p(a + s, r - .1), y + .02, .16)
    k.sign("÷2", 0, y - .02, z - .72, 1.7, 1.45, mat="cream", letter=2)
