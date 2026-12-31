"""A checked floor in front of the jelly works."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    def tiles():
        for i in range(14):
            for j in range(3):
                x, y = -4.74 + i * .729, -1.95 + j * .55
                if not (abs(x) < 1.3 and j > 0):
                    k.box("purple" if (i + j) % 2 else "white", x, y, 0, .729, .55, .1)
    k.on_ground(tiles)
