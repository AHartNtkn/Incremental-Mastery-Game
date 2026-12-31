"""Next in line: a block lying on the path, waiting its turn."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    pts = [(-3.75, -1.9), (-1.85, -1.9), (-2.3, -.75), (-3.3, -.75)]
    s["tile"](k, "green", pts, .55)
    for x in (-3.1, -2.5):
        k.box("black", x, -1.35, .55, .2, .28, .05, no_shadow=True)
    k.box("black", -2.8, -1.7, .55, .5, .15, .05, no_shadow=True)
