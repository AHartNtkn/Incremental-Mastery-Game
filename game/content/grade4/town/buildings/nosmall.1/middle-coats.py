"""The middle pair painted."""
from pathlib import Path
import runpy

doll = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s, mat in zip(doll["SIDES"], ("red", "blue")):
        x, y, z = doll["MIDS"]
        doll["little_body"](k, s * x, y, z, doll["MID"], mat, .001)
        doll["little_rim"](k, s * x, y, z, doll["MID"], "yellow", .03)
