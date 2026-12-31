"""A sea painted round the great bucket."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    z0, z1 = S["BAND"]
    S["slab"](k, "cream", -.05, .03, z0, z1)
    for i in range(-3, 4):
        x = i * .52
        S["slab"](k, "blue", -.07, .02, z0, z0 + .26, x - .26, x + .26)
        S["slab"](k, "blue", -.07, .02, z0 + .26, z0 + .42, x - .12, x + .14)
