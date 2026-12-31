"""A golden star on the very top of the wheel."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x, z = W["at"](90, W["R"])
    Y = W["Y"] - .1
    for half, foot, h in ((.15, .75, .25), (.3, .55, .2), (.75, .35, .25), (.5, .2, .15), (.4, 0, .2)):
        k.box("lamp", 0, Y, z + .92 + foot * .85, 2 * half, .2, h, no_shadow=True, colour="#ffe860")
