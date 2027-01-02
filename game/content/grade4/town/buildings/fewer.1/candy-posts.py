"""Candy stripes up both sides of the tower."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in s["SIDES"]:
        z, i = s["FOOT"], 0
        while z < s["PUCK"] - .01:
            h = min(4 / 7, s["PUCK"] - z)
            k.box("white" if i % 2 else "red", side * .82, -.06, z, .36, .08, h, no_shadow=True)
            z, i = z + h, i + 1
