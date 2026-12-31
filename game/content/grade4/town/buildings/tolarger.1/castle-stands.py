"""A sandcastle under each shelf."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in (-1, 1):
        x = side * S["SIDE"]
        k.box("bread", x, .08, 0, 1.82, 1.0, S["SHELF"])
        for i in range(4):
            k.box("tape", x - .72 + i * .48, -.02, S["SHELF"] - .28, .3, .1, .5)
        k.box("cocoa", x, .04, 0, .55, .04, .65)
