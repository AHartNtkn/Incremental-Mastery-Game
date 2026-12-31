"""The board of little keys that would not do: two, three, five and seven notches, each on its hook."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    f = B["FRONT"]
    k.box("black", 0, f - .08, 2.1, 2.88, .08, 1.36)
    k.box("metal", 0, f - .16, 3.3, 2.88, .08, .12)
    for x in (-1.05, -.35, .35, 1.05):
        k.disc("lamp", x, f - .2, 3.0, .3, .08, colour="#fff000")
        k.disc("black", x, f - .23, 3.0, .11, .05)
        k.box("lamp", x, f - .18, 2.18, .16, .08, .6, colour="#fff000")
        k.box("lamp", x + .14, f - .18, 2.18, .2, .08, .18, colour="#fff000")
