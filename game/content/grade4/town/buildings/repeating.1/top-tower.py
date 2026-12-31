"""A little lookout on top of the roof, with its own pink hat and a flag."""
import math
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    cy, z = b["CY"], b["APEX"] - .5
    k.cyl("cream", 0, cy, z, .95, .2)
    k.cyl("teal", 0, cy, z + .2, .78, .75)
    for x in (-.34, .34):
        k.box("window", x, cy - .82, z + .32, .36, .1, .5)
    k.cyl("cream", 0, cy, z + .95, .98, .14)
    k.cone("pink", 0, cy, z + 1.09, 1.02, .04, 1.05)
    k.box("black", 0, cy, z + 2.0, .12, .12, .8)
    k.box("purple", .56, cy, z + 2.35, 1.0, .08, .45)
