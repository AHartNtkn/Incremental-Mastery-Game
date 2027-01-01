"""A crank sharpener, to put a point back on the arrows."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    x, y = 2.1, -1.75
    k.box("red", x, y, 0, 1.3, .5, 1.05)
    k.box("metal", x, y, 1.05, 1.34, .5, .2)
    k.disc("cream", x - .2, y - .05, .55, .4, .1, no_shadow=True)
    k.disc("black", x - .2, y - .1, .55, .24, .1, no_shadow=True)
    k.box("metal", x + .85, y, .5, .4, .2, .2)
    k.box("metal", x + 1.05, y - .02, .5, .2, .2, .7)
    k.ball("yellow", x + 1.05, y - .02, 1.25, .2)
