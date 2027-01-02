"""Prizes in both windows: a teddy and bright balls."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    w = s["WINDOW"]
    for side in s["SIDES"]:
        x, z = side * w["x"], w["z"]
        k.box("navy", x, .1, z, w["w"], .03, w["h"], no_shadow=True)
        k.box("cream", x, .08, z + .55, w["w"], .02, .1, no_shadow=True)
        for dx, mat in ((-.24, "red"), (.24, "yellow")):
            k.disc(mat, x + dx, .06, z + .27, .24, .02, no_shadow=True)
        for dx, dz, r in ((0, .83, .2), (-.17, 1.01, .1), (.17, 1.01, .1)):
            k.disc("card", x + side * .0 + dx, .06, z + dz, r, .02, no_shadow=True)
