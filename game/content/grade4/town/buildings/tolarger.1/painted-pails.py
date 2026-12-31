"""The two little tin pails painted red and filled."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in (-1, 1):
        x, z = side * S["SIDE"], S["SHELF"] + .22
        S["pail"](k, "red", x, .22, z, S["PL"], S["PT"], S["PH"], .03)
        k.box("blue", x, .29, z + S["PH"] + .17, S["PT"] - .1, .55, .02)
