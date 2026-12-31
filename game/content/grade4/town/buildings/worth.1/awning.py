"""Red premiere doors with round windows, under a little gold awning."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))

def draw(k):
    x = B["DOOR"]
    k.box("red", x, -.2, 0, 1.1, .08, 1.8)
    k.box("yellow", x, -.23, 0, .1, .04, 1.8)
    for s in (-1, 1):
        k.disc("lamp", x + s * .3, -.27, .8, .2, .05)
    k.awning(x, -.2, 2.08, 1.4, a="yellow", b="cream", d=.25)
