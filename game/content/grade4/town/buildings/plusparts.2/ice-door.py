"""A red door in an arch of ice."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.disc("white", 0, -.2, 1.15, .82, .1, colour=S["SNOW"])
    k.box("white", 0, -.2, 0, 1.64, .1, 1.15, colour=S["SNOW"])
    k.disc("red", 0, -.26, 1.22, .56, .06)
    k.box("red", 0, -.26, 0, 1.12, .06, 1.22)
    k.box("white", 0, -.28, 0, .1, .04, 1.75, colour="#7c2938")
    for x in (-.2, .2):
        k.ball("yellow", x, -.3, .85, .11)
