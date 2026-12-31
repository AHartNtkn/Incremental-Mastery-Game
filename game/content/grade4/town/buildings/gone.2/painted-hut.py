"""The ticket hut is painted cream, with a red door."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    y = W["HUT"]
    k.box("bluechalk", 0, y - .04, 0, 2.9, .9, 2.4)
    k.door(0, y - .05, mat="red", step=False)
    k.box("yellow", .3, y - .35, .8, .2, .1, .2)
    for x in (-1.12, 1.12):
        k.box("white", x, y - .1, .66, .66, .1, 1.18)
        k.window(x, y - .08, .8, .36, .9)
