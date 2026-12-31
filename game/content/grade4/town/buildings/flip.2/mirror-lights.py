"""Show lights all round the looking-glass."""
import math
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    R, LOW, HIGH = (S[n] for n in ("R", "LOW", "HIGH"))
    r = R - .13
    spots = [(r * math.cos(a), HIGH + r * math.sin(a)) for a in (math.pi * (j + .5) / 4 for j in range(4))]
    spots += [(side * r, z) for side in (-1, 1) for z in (LOW, LOW + .95, LOW + 1.9)]
    for x, z in spots:
        k.ball("white", x, -.24, z, .17)
