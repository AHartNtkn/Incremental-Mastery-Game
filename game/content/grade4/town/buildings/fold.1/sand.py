"""Starfish Sand: the sea bed along the bottom, a starfish on each half."""
import math
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in (-1, 1):
        S["rect"](k, "yellow", side, 0, S["M"], S["EDGE"], S["LOW"] - .12, .03, thick=.05)
        cs, cz = 2.3, .74
        star = [(cs + r * math.sin(i * math.pi / 5), cz + r * math.cos(i * math.pi / 5)) for i, r in enumerate([.52, .23] * 5)]
        for i in range(10):
            S["leaf"](k, "red", side, [(cs, cz), star[i], star[(i + 1) % 10]], .06)
