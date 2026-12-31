"""Golden corners for the frame, and a golden star on the hoist."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
shape, flat, round_ = B["shape"], B["flat"], B["round_"]


def draw(k):
    for x in (-30, 23):
        for h in (0, 35):
            flat(k, "brass", x, h, 7, 8, .12)
            flat(k, "lamp", x + 2, h + 3, 3, 2, .15)
    points = [(5.5 if i % 2 == 0 else 2.4) for i in range(10)]
    at = [(r * math.cos(math.pi / 2 + i * math.pi / 5), 67 + r * math.sin(math.pi / 2 + i * math.pi / 5)) for i, r in enumerate(points)]
    for i in range(10):
        shape(k, "yellow", [(0, 67), at[i], at[(i + 1) % 10]], .2)
