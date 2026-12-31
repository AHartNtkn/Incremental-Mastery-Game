"""Slabs of steel and stone either side of the way in."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.on_ground(lambda: [k.box("metal" if (i + j) % 2 else "cream", s * (.9 + .5 * i), -1.85 + .7 * j, 0, .5, .7, .06) for s in (-1, 1) for i in range(3) for j in range(2)])
