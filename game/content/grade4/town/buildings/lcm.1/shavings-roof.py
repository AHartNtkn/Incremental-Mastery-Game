"""Pencil shavings for shingles, red at the rim, and the little gold bell on top."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    peak = P["PEAK"]
    n = 8
    for side in (-1, 1):
        for i in range(n):
            (x0, z0), (x1, z1) = P["along"](side, i / n), P["along"](side, (i + 1) / n)
            k.leaning("card" if i % 2 else "wood", x0, z0 + .04, x1, z1 + .04, -.421, .65, 3.12)
        for i in range(n):   # the painted rim of each shaving, scalloped
            x, z = P["along"](side, (i + .5) / n)
            k.disc("red", x, -.47, z - .04, .21, .1, no_shadow=True)
    k.cyl("brass", 0, -.55, peak + .08, .42, .18)
    k.ball("yellow", 0, -.55, peak + .52, .34, 1.15)
