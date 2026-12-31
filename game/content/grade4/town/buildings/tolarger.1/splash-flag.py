"""A flag on the top of the great handle."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    z = S["HIGH"] + .26 + 1.8 + .38
    k.box("black", -.3, .6, z, .14, .14, 1.35)
    k.box("red", .38, .6, z + .5, 1.3, .1, .8)
    k.box("cream", .38, .56, z + .8, 1.3, .04, .22)
