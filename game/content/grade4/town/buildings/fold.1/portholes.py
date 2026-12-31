"""Lifebuoy Windows: a red and white lifebuoy round each round window."""
import math
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    s, z, r = S["PORT"]
    for side in (-1, 1):
        S["window"](k, side, "red", .302)
        for i in range(4):     # the white bands of a lifebuoy
            a = math.pi / 4 + i * math.pi / 2
            band = [(s + q * math.cos(a + d), z + q * math.sin(a + d)) for q, d in ((r - .2, -.3), (r - .05, -.2), (r - .05, .2), (r - .2, .3))]
            S["leaf"](k, "white", side, band, .34, thick=.02)
