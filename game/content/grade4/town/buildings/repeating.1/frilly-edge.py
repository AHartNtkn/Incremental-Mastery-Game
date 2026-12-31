"""A golden hem round the roof, hung with bobbles."""
import math
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for i in range(16):
        if i not in (7, 8, 9):   # the back slices are seen edge on
            b["wedge"](k, "yellow", i, .01, b["EAVE"] + b["HEM"])
    for x, y in b["ring"](b["EA"], b["EB"])[:-1]:
        if y < b["CY"] + .5:
            k.ball("red", x, y - .08, b["EAVE"] + .02, .24)
