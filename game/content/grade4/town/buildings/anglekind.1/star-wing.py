"""A wing on the right, the star dancer's dressing room."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    E, F = S["HALF"], S["END"]
    S["walls"](k, E, F)
    S["post"](k, F - .13)
    x = (E + F) / 2
    S["curtains"](k, x, .9, .5, 1.15)
    for dx, z, w, h in ((0, 2.55, .2, .24), (0, 2.35, .72, .2), (0, 2.2, .4, .16), (-.2, 2.02, .2, .2), (.2, 2.02, .2, .2)):
        k.box("yellow", x + dx, -.14, z, w, .08, h, colour="#ffe070")
