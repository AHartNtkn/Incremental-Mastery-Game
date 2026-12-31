"""The great bucket painted red, round the door, the windows and the hoops."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    across, z0, z1 = S["PORCH"]
    top = S["BAND"][0] - .14
    S["slab"](k, "red", -.04, .03, 0, z0)
    S["slab"](k, "red", -.04, .03, z0, z1, -9, -across)
    S["slab"](k, "red", -.04, .03, z0, z1, across, 9)
    S["slab"](k, "red", -.04, .03, z1, top)
