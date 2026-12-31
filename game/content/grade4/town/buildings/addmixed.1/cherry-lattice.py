"""Bright fruit under wide lattice strips on the big pie, the coming quarter too, and a cherry where they meet."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    w, r = B["wedge"], B["BIG"]
    for cx, cy, z, q in B["QUARTERS"]:
        a, top = 90 * q, z + B["THICK"]
        w(k, "apple", cx, cy, top, r - .36, .08, a, a + 90, .1)
        mid = math.radians(a + 45)
        for axis, s in ((0, math.cos(mid)), (1, math.sin(mid))):
            w(k, "lamp", cx, cy, top, r - .37, .14, a, a + 90, .1, slab=(axis, math.copysign(r * .36, s), .5))
    k.ball("red", -.02, 2.72, 5.9, .36)
