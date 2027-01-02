"""A bright red front door with a brass knob and a lamp beside it."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = B["DOOR"]
    k.box("red", x, -.2, .12, 1.2, .1, 1.56)
    k.box("brass", x + .35, -.26, .8, .22, .08, .22)
    k.box("black", x + .98, -.16, 1.5, .1, .1, .5)
    k.ball("lamp", x + .98, -.26, 1.5, .3)
