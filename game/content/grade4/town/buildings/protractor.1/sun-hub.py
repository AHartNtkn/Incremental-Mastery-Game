"""A golden sun wheel where the two arms meet, with a red jewel in its middle."""
import math
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def round_(mat, r, y, **kw):
        W["slab"](k, mat, [(r * math.cos(i * math.pi / 8), W["CZ"] - r * W["K"] * math.sin(i * math.pi / 8)) for i in range(16)], y, .1, no_shadow=True, **kw)
    round_("yellow", .62, -.45, colour="#ffe000")
    round_("lamp", .4, -.49)
    round_("red", .2, -.53)
