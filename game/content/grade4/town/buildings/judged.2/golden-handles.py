"""A great golden handle at each end, to carry it by."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W = s["W"]
    for side in (-1, 1):
        for z in (1.35, 2.65):
            s["gold"](k, side * (W / 2 + .36), .1, z, .48, .3, .32)
        s["gold"](k, side * (W / 2 + .58), .1, 1.35, .34, .3, 1.62)
