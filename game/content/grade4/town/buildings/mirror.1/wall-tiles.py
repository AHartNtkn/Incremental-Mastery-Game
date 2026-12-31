"""The whole front tiled sea green, round the places of the doorway and the portholes."""
import math
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for i in range(22):
        z = i * .1
        parts = [(-3.95, -1.05), (1.05, 3.95)]
        h = .6 ** 2 - (z + .05 - min(max(z + .05, .85), 1.15)) ** 2
        if h > 0:
            for x in S["WINDOWS"]:
                w = math.sqrt(h)
                parts = [p for a, b in parts for p in ((a, min(b, x - w)), (max(a, x + w), b)) if p[1] - p[0] > .02]
        for a, b in parts:
            k.box("teal", (a + b) / 2, -.03, z, b - a, .03, .1)
