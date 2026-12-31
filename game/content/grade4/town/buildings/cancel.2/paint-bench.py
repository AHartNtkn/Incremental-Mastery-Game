"""A bench of paint pots and a brush."""
from pathlib import Path
import runpy

doll = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x, y = 2.75, -1.55
    for e in (-.75, .75):
        k.box("darkwood", x + e, y + .05, 0, .2, .3, .45)
    k.box("lightwood", x, y, .45, 1.9, .5, .16)
    for i, mat in enumerate(("red", "yellow", "blue")):
        a = x - .6 + i * .55
        k.cyl("metal", a, y + .25, .61, .22, .34)
        k.cyl(mat, a, y + .25, .95, .18, .08)
    k.box("wood", x + .8, y + .2, .61, .1, .1, .5)
    k.box("black", x + .8, y + .18, 1.0, .18, .14, .2)
