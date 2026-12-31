"""The other mug of cocoa on its wafer, with a slim foil slide from the house's side down into it."""
import runpy
from pathlib import Path

M = runpy.run_path(str(Path(__file__).with_name("mugs.py")))


def draw(k):
    M["mug"](k, 1)
    M["mallow"](k, 4.3, -.65, "pink")
    foil = dict(colour="#e6e3e3")
    k.box("metal", 2.9, -.05, 3.08, .6, 1.1, .2, **foil)          # where riders sit to push off
    for x0, z0, x1, z1 in ((3.05, 3.14, 4.2, 2.08), (4.1, 2.12, 4.8, 1.86)):   # steep, then a flat lip
        k.leaning("metal", x0, z0, x1, z1, .1, .28, .85, **foil)
        for y in (0, .9):
            k.leaning("red", x0, z0 + .27, x1, z1 + .27, y, .24, .12)
