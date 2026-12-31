"""The painter's easel, with a picture half done."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
shape, flat, round_ = B["shape"], B["flat"], B["round_"]


def draw(k):
    for dx in (-.55, .55):
        k.leaning("wood", -3.0 + dx, 0, -3.0 + dx * .3, 1.6, -1.8, .14, .12)
    k.box("white", -3.0, -1.93, .35, 1.4, .1, 1.2)
    k.disc("yellow", -3.0, -1.97, .98, .42, .05)
    k.disc("cocoa", -3.0, -2.0, .98, .2, .05)
