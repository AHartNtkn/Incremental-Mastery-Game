"""A wing on the left, with the ticket window."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    E, F = S["HALF"], S["END"]
    S["walls"](k, -F, -E)
    S["post"](k, -F + .13)
    x = -(E + F) / 2
    k.window(x, 0, 1.0, 1.0, .95)
    k.box("lightwood", x, -.5, .72, 1.5, .5, .16)
    k.box("yellow", x, -.18, 2.25, 1.2, .08, .42)
    for dx in (-.3, 0, .3):
        k.box("red", x + dx, -.22, 2.36, .14, .04, .2)
