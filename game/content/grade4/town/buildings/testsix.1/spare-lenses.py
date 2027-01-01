# Two more lenses, waiting their turn on the nosepiece.
from pathlib import Path
import runpy

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



import math


def draw(k):
    cx, cz = B["HUB"]
    for side in (-1, 1):
        a = math.radians(56 * side)
        at = lambda t: (cx + math.sin(a) * t, cz - math.cos(a) * t)
        k.leaning("teal", *at(.6), *at(2.2), .6, 1.15, .7)
        k.leaning("yellow", *at(1.4), *at(1.75), .57, 1.15, .7)
        k.leaning("black", *at(2.2), *at(2.5), .65, .75, .55)
