"""Folding Sunrise: a sun on top, half on each half."""
import math
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    H = S["H"]
    quarter = lambda r: [(0, H)] + [(r * math.sin(i * math.pi / 16), H + r * math.cos(i * math.pi / 16)) for i in range(9)]
    for side in (-1, 1):
        S["leaf"](k, "orange", side, quarter(1.42), .02)
        S["leaf"](k, "yellow", side, quarter(.98), .08)
        S["rect"](k, "mat", side, 0, H, .09, H + 1.4, .2)
