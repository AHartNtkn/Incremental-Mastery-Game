"""A red carpet with gold edges, up to the door."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    def lay():
        k.box("yellow", 0, -1.9, 0, 1.3, 1.45, .16)
        k.box("red", 0, -1.8, .02, .94, 1.35, .16)
        for y in (-1.65, -1.2, -.75):
            k.box("yellow", 0, y, .04, .24, .18, .16)
    k.on_ground(lay)
