"""Two big leaves, one each side of the flower."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
shape, flat, round_ = B["shape"], B["flat"], B["round_"]


def draw(k):
    for s in (-1, 1):
        for x, h, r in ((17, 12, 4.5), (20, 16, 2.5)):
            round_(k, "lightleaf", s * x, h, r, .06)
        flat(k, "leaf", 14 if s > 0 else -21, 11, 7, 1, .09)
