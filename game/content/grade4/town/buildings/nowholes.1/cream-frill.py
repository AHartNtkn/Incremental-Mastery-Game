"""Whipped cream piped all along the edge of the roof."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    W, H = B["W"], B["H"]
    for i in range(11):
        k.ball("white", -W / 2 - .15 + (i + .5) * (W + .3) / 11, -.14, H + .06, .31, 1.05)
