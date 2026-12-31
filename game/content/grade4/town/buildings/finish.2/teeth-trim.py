"""A saw-toothed red edge standing right along the front of the deck."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    z = B["TOP"]
    k.box("red", 0, -.05, z, 9.8, .14, .18)
    for i in range(14):
        x = -4.9 + i * .7
        B["tooth"](k, "red", (x, z + .16), (x + .7, z + .16), (x + .7, z + .75), -.05, .14)
