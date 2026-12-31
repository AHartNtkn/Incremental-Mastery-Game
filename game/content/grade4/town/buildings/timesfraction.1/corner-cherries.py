"""A giant cherry on each corner of the roof."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    ROOF = J["ROOF"]
    for side in (-1, 1):
        x = side * 4.8
        k.ball("apple", x, -.25, ROOF + .02, .42)
        k.box("white", x - .22, -.7, ROOF + .1, .14, .06, .2, colour="#ffffff", no_shadow=True)
        k.leaning("leaf", x, ROOF + .36, x - side * .22, ROOF + .9, -.25, .14, .12)
