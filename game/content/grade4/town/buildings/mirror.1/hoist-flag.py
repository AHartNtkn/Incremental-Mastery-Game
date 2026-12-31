"""The builder's red flag on the hoist, and a brass pulley for the rope."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    hung = S["TOP"] + S["LIFT"]
    x = (S["left"](10) + S["left"](12)) / 2
    k.disc("brass", x, -.2, hung + .45, .33, .1)
    k.disc("black", x, -.25, hung + .45, .1, .05)
    k.box("black", S["POLE"], .1, hung + .35, .14, .14, .9)
    k.box("red", S["POLE"] + .33, .1, hung + .75, .6, .1, .5)
