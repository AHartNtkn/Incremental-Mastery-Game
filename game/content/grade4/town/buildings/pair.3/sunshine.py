"""The 12 in a sun window."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    Z0 = B["Z0"]

    def half(mat, r, y, d, **kw):
        sides = [((math.cos(a), 0, math.sin(a)), r + math.sin(a) * Z0) for a in (i * math.pi / 12 for i in range(24))]
        k.poly(mat, sides + [((0, 0, -1), -Z0), ((0, -1, 0), -y), ((0, 1, 0), y + d)], (-r, y, Z0), (r, y + d, Z0 + r), **kw)

    half("orange", 1.2, -.3, .05, colour="#ffb04a")
    half("yellow", .95, -.33, .03, colour="#ffff66")
    k.box("orange", 0, -.3, 2.15, 1.9, .05, Z0 - 2.15, colour="#ffb04a")
    k.box("yellow", 0, -.36, 2.15, 1.6, .03, 1.5, text="12", ink="navy", letter=2, colour="#ffff66")
