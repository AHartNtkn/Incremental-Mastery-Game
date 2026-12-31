"""Pink petals painted round the canvas."""
import math
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    # above the hem, where the frill goes
    low, top = b["EAVE"] + b["HEM"] + .1, b["EAVE"] + .68 * (b["APEX"] - b["EAVE"])
    for i in range(16):
        if i not in (6, 7, 8, 9, 10):   # the back slices are seen edge on
            b["wedge"](k, "white" if i % 2 else "pink", i, .03, top, low)
