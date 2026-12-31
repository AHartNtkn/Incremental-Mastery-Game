"""Fairground bulbs along both station platforms."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for side in (-1, 1):
        x, z = side * B["STATION"], B["FOOT"] - .06
        k.box("black", x, -.64, z + .14, 2.3, .1, .12, no_shadow=True)      # the wire
        for i in range(4):
            a = x - .96 + i * .64
            k.disc("lamp", a, -.72, z, .25, .08, colour="#ffe23a", no_shadow=True)
            k.disc("cream", a - .05, -.76, z + .06, .09, .04, colour="#ffffff", no_shadow=True)
