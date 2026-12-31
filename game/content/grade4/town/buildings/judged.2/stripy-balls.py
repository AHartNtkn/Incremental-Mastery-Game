"""A white stripe round each of the four balls."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    tilt = (.45, 0, .89)
    for x, y, z, r in s["BALLS"]:
        s["sphere"](k, "white", x, y, z, r, [(tilt, .2), ((-tilt[0], 0, -tilt[2]), .2)])
