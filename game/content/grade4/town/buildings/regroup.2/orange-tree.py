"""A little orange tree in a tub."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.cyl("terracotta", -4.0, -1.45, 0, .5, .4)
    for x in (-4.3, -3.7):
        k.ball("lightleaf", x, -1.45, .65, .48)
    for x, z in ((-4.5, .6), (-4.0, .85), (-3.55, .55)):
        k.ball("orange", x, -1.75, z, .24, colour=B["RIND"])
