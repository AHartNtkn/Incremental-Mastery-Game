"""A golden hoop round the great bucket's mouth, and a golden grip on its handle."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["slab"](k, "yellow", -.05, .03, S["HOOP"], S["HIGH"])
    k.box("yellow", 0, -.11, S["HIGH"], S["TOP_W"] + .26, .03, .26)
    S["handle"](k, "yellow", 0, .6, S["HIGH"] + .26, S["TOP_W"] / 2, 1.8, .2, .34, .66)
