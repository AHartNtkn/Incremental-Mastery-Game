"""How far the brush has come, written on the canvas."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.at(0, -H["FWD"])
    CZ = H["CZ"]
    k.box("cream", -.05, -.56, CZ + .4, 2.2, .1, 1.44, text="270", ink="navy", letter=2, colour=H["CANVAS"])
    for dx, dz in ((0, .14), (0, -.14), (-.1, 0), (.1, 0)):   # the little ring for degrees
        k.box("navy", 1.2 + dx, -.6, CZ + 1.48 + dz, .1, .06, .14, no_shadow=True)
