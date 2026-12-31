"""A red and white scalloped edge all along the roof."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
shape, flat, round_ = B["shape"], B["flat"], B["round_"]


def draw(k):
    n = 10
    for i in range(n):
        x = -3.1 + (i + .5) * .62
        mat = "white" if i % 2 else "red"
        k.box(mat, x, -.22, 2.82, .62, .3, .26)
        k.disc(mat, x, -.22, 2.82, .24, .1)
