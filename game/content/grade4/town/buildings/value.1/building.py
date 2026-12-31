"""Value of an expression: a chalk courthouse with a court inside a court; the innermost, round the door, comes first."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


STONE = "#efe0bc"              # pale stone: the white courts stand out from it


def draw(k):
    # the platform and its one step
    k.box("chalk", 0, -.7, 0, 6.6, 2.1, .9)
    k.box("chalk", 0, -1.0, 0, 2.2, .3, .45)
    # the hall and its slate roof, its back edges drawn in chalk
    k.box("white", 0, 1.4, 0, 6.6, 2.2, 6.6, colour=STONE)
    k.gable("board", 0, 1.1, 6.6, 6.4, 2.6, 2.8)
    for s in (-1, 1):
        k.leaning("chalk", s * 3.2, 6.6, 0, 9.4, 3.45, .3, .25)
        k.box("chalk", s * 3.1, 1.1, 6.5, .22, 2.6, .22)
        S["window"](k, s * 2.38, 1.4, 2.4, .35, 1.3)
        k.box("chalk", s * 3.17, 1.32, .9, .2, .1, 5.6)
    k.box("chalk", 0, 1.0, 6.45, 6.5, .12, .22)
    k.disc("chalk", 0, 1.32, 5.45, .62, .1)
    k.disc("bluechalk", 0, 1.26, 5.45, .45, .1, colour="#7fc0dc")
    k.box("chalk", 0, 1.22, 5.0, .1, .06, .9)
    k.box("chalk", 0, 1.22, 5.4, .9, .06, .1)
    # two low side rooms under their own slate roofs
    for s in (-1, 1):
        x = s * S["ROOMS"]
        k.box("chalk", x, .7, 0, 1.6, 1.2, 2.0)
        k.box("chalk", x, .55, 2.0, 1.7, 1.5, .2)
        k.gable("board", x, .6, 2.2, 1.6, 1.3, 1.0)
        for side in (-.72, .72):
            k.leaning("chalk", x + side, 2.27, x, 3.2, .55, .18, .1)
        S["window"](k, x, .7, .6, .9, 1.05)
    # the innermost court
    S["court"](k, "blue", .5, 1.05, "bluechalk", 3.1, .7, .22)
    k.door(0, .75, .9, w=1.2, h=1.8, mat="red", step=False)
