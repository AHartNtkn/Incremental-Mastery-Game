"""The left wing: a teal wall under the deck with the mill's big water wheel turning on it."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = -(B["HALF"] + 4.9) / 2
    k.box("teal", x, .02, 0, 4.9 - B["HALF"], 4.5, B["EAVE"])
    k.box("cream", x, -.02, B["EAVE"] - .14, 4.9 - B["HALF"], .06, .14)
    cx, z, r = -3.72, 1.55, .96
    k.disc("darkwood", cx, -.12, z, r - .1, .14)
    n = 20
    for i in range(n):
        a, b = i * math.tau / n, (i + 1) * math.tau / n
        k.leaning("lightwood", cx + r * math.cos(a), z + r * math.sin(a), cx + r * math.cos(b), z + r * math.sin(b), -.32, .22, .2)
    for i in range(8):
        a = i * math.tau / 8
        k.box("lightwood", cx + (r + .1) * math.cos(a), -.42, z + (r + .1) * math.sin(a) - .13, .26, .34, .26)
        k.leaning("lightwood", cx, z, cx + r * math.cos(a), z + r * math.sin(a), -.26, .14, .14)
    k.disc("red", cx, -.45, z, .28, .2)
