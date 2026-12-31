"""The trunk grown stout and striped like a stick of rock, in a deep red tub."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    y, z = B["Y"], B["H"] + .31
    k.cyl("red", 0, y, z, .6, .3)
    for i in range(6):
        k.cyl("red" if i % 2 else "white", 0, y, z + .3 + i * .13, .35, .13)
