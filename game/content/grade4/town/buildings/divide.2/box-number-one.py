"""A little box, filled and ready to go."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    x, y = -4.27, -1.35
    for i, mat in enumerate(("red", "teal", "purple", "red")):
        p["crayon"](k, mat, x - .51 + i * .34, y + .35, .4, 1.95, .17)
    k.box("yellow", x, y, 0, 1.44, .2, 1.2, colour=p["YELLOW"])
    for s in (-1, 1):
        k.box("yellow", x + s * .55, y, 1.2, .34, .2, .4, colour=p["YELLOW"])
    k.box("teal", x, y - .05, 0, 1.44, .08, .35)
    k.box("white", x, y - .06, .55, 1.0, .08, .45)
    k.box("teal", x, y - .1, .68, .6, .06, .18)
