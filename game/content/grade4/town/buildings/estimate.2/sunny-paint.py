"""Sunshine paint on both booths, round their windows."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    w = s["WINDOW"]
    for side in s["SIDES"]:
        inner, outer = 1.5, 3.5                       # from the tower's foot to the booth's corner
        left, right = w["x"] - w["w"] / 2 - .15, w["x"] + w["w"] / 2 + .15
        for x0, x1, z0, z1 in ((inner, left, 1.05, 2.45), (right, outer, 1.05, 2.45), (left, right, w["z"] + w["h"] + .2, 2.45)):
            k.box("yellow", side * (x0 + x1) / 2, .22, z0, x1 - x0, .03, z1 - z0, colour=s["GOLD"], no_shadow=True)
