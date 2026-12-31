"""Two windows in the hill."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x in (-1.7, 1.7):
        k.box("cream", x, -.2, .51, 1.2, .2, 1.28, no_shadow=True)
        k.box("window", x, -.26, .7, .9, .1, 1.0, no_shadow=True)
