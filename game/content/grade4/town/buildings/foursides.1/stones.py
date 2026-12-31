"""Stepping stones in two of the shapes."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def lay():
        s["tile"](k, "yellow", [(-1.35, -2.0), (-.25, -2.0), (-.25, -1.15), (-1.35, -1.15)], .15)
        s["tile"](k, "yellow", [(.8, -2.0), (1.5, -1.55), (.8, -1.1), (.1, -1.55)], .15)
    k.on_ground(lay)
