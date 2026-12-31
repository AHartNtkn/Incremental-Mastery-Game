"""The cars' wooden tubs are painted bright blue."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x, z in W["places"]():
        y = W["CAR"]
        k.box("blue", x, y - .2, z - 1.93, 2.26, .1, .46, colour="#5596c4")
        k.box("cream", x, y - .25, z - 1.64, 2.3, .1, .2)
        for dx in (-.75, 0, .75):
            k.box("cream", x + dx, y - .25, z - 1.84, .18, .1, .2)
        for side in (-1.1, 1.1):
            k.box("blue", x + side, y - .06, z - 1.5, .14, .1, .8, colour="#5596c4")
