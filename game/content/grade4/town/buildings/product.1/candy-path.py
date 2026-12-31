"""A chequered path of pink and white sugar squares up to the door."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    def lay():
        for i in range(4):
            for j in range(3):
                k.box("pink" if (i + j) % 2 else "cream", -.9 + i * .6, -1.98 + j * .37, 0, .6, .37, .1)
    k.on_ground(lay)
