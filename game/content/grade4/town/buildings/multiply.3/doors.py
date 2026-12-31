"""Red double doors under a little rounded hood."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = -1.1
    k.box("cream", x, -.08, 0, 1.7, .08, 2.15)
    k.disc("cream", x, -.08, 2.0, .85, .08)
    k.box("red", x, -.18, 0, 1.3, .1, 2.0)
    k.disc("red", x, -.18, 2.0, .65, .1)
    k.box("cream", x, -.2, 0, .1, .02, 2.55)
    for side in (-.25, .25):
        k.ball("yellow", x + side, -.24, .95, .12)
