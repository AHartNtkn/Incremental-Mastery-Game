"""A forecourt of red, yellow and green slabs, again and again."""
import math
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    def lay():
        for row, y in enumerate((-1.95, -1.0)):
            for i in range(9):
                x = -4.4 + 1.1 * i
                if row and abs(x) < .5:
                    continue          # the doorstep
                k.box(("red", "yellow", "green")[(i + row) % 3], x, y, 0, 1.0, .88, .08)
    k.on_ground(lay)
