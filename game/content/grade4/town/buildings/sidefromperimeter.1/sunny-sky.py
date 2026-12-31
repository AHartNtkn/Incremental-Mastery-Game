"""A sun and a cloud painted in the picture's sky."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
shape, flat, round_ = B["shape"], B["flat"], B["round_"]


def draw(k):
    round_(k, "lamp", -18, 29, 3.6, .04)
    for x, h, r in ((15, 28, 2.8), (18, 30, 3.2), (20, 28, 2.6)):
        round_(k, "white", x, h, r, .04)
