"""A red carpet rolled out from the door, with a gold post at each corner of its end."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))

def draw(k):
    x = B["DOOR"]
    k.box("red", x, -2.0, 0, 1.4, 1.1, .08)
    for s in (-1, 1):
        k.cyl("brass", x + s * .85, -1.8, 0, .12, .8)
        k.ball("yellow", x + s * .85, -1.8, .9, .18)
