"""A tall window in a white frame on each side."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x in (B["X"][0], B["X"][2]):
        k.box("cream", x, -.14, .36, 1.45, .12, 1.4)
        k.box("window", x - .32, -.2, .5, .55, .1, 1.12)
        k.box("window", x + .32, -.2, .5, .55, .1, 1.12)
