"""A rim of blue blocks round the house, just inside the arch."""
import math
import runpy
from pathlib import Path


def draw(k):
    b = runpy.run_path(str(Path(__file__).with_name("building.py")))
    for i in range(12):
        b["wedge"](k, "blue" if i % 2 else "navy", math.radians(15 * i + 7.5), math.radians(7.5), 2.14, 2.52, b["SPRING"], .18, .12)
    for s in (-1, 1):
        k.box("blue", s * 2.33, .18, 0, .38, .12, b["SPRING"])
