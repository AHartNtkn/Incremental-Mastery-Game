"""Value of an expression: a chalk courthouse with a court inside a court; the innermost, round the door, comes first."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    # the platform and its one step
    k.box("chalk", 0, -.7, 0, 6.6, 2.1, .9)
    k.box("chalk", 0, -1.0, 0, 2.2, .3, .45)
    # the hall and its slate roof, its back edges drawn in chalk
    k.box("board", 0, 1.4, 0, 6.6, 2.2, 6.6)
    k.gable("board", 0, 1.1, 6.6, 6.4, 2.6, 2.8)
    for s in (-1, 1):
        k.leaning("chalk", s * 3.2, 6.6, 0, 9.4, 3.45, .3, .25)
        k.box("chalk", s * 3.1, 1.1, 6.5, .22, 2.6, .22)
        S["window"](k, s * 2.38, 1.4, 2.4, .35, 1.3)
        k.box("chalk", s * 3.17, 1.32, .9, .2, .1, 5.6)
    k.box("chalk", 0, 1.0, 6.45, 6.5, .12, .22)
    # two low side rooms
    for s in (-1, 1):
        x = s * S["ROOMS"]
        k.box("chalk", x, .7, 0, 1.6, 2.4, 2.2)
        k.box("bluechalk", x, .55, 2.2, 1.7, 2.7, .25)
    # the innermost court
    S["court"](k, "blue", .5, 1.05, "bluechalk", 3.1, .7, .22)
    k.door(0, .75, .9, w=1.2, h=1.8, mat="red", step=False)
