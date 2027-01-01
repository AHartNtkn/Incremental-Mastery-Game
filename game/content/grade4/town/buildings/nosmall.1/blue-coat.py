"""The bottom number's great doll painted blue."""
from pathlib import Path
import runpy

doll = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x, y, z = doll["BIGS"]
    doll["great_body"](k, 1 * x, y, z, "blue", .001)
    doll["great_rims"](k, 1 * x, y, z, "yellow", .03)
