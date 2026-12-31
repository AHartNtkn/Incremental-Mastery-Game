"""A giant mug of cocoa on a wafer, with marshmallows and a red ladder to climb in by."""
import runpy
from pathlib import Path

M = runpy.run_path(str(Path(__file__).with_name("mugs.py")))


def draw(k):
    M["mug"](k, -1)
    M["mallow"](k, -4.45, .05, "pink")
    M["mallow"](k, -4.2, -.65, "white")
    for side in (-.42, .42):
        k.box("red", -3.4 + side, -1.72, .3, .2, .16, 2.1)
        k.box("red", -3.4 + side, -1.72, 2.24, .2, .75, .16)
    for z in (.65, 1.2, 1.75):
        k.box("red", -3.4, -1.7, z, .84, .12, .17)
