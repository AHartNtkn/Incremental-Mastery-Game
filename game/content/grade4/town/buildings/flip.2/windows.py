"""A baby shape peeping out of each window: circle and triangle one way, triangle and circle the other."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in (-1, 1):
        for at, kind in S["WINDOWS"]:
            x = side * at
            if kind == "circle":
                S["oval"](k, "red", x, -.16, .98, .4, .48, .03)
            else:
                k.gable("yellow", x, -.16, .5, .9, .03, 1.2, colour="#ffe000")
            for dx in (-.12, .12):
                k.box("white", x + dx, -.18, .82, .2, .02, .34)
                k.box("black", x + dx - side * .05, -.19, .82, .1, .01, .18)
