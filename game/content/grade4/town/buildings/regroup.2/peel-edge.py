"""A scalloped edge of orange peel round the middle roof."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    H, W = B["H"], B["W"]
    k.box("orange", 0, -.24, H, 2 * W + .1, .12, .35, colour=B["RIND"])
    n = 6
    for i in range(n):
        x = -W + (i + .5) * 2 * W / n
        k.disc("orange", x, -.24, H, .26, .1, colour=B["PITH"] if i % 2 else B["RIND"])
