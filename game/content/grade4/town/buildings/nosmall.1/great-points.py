"""The great dolls' blunt caps sharpened into tall pencil points."""
from pathlib import Path
import runpy

doll = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    R = doll["BIG"]
    for s in doll["SIDES"]:
        x, y, z = doll["BIGS"]
        doll["point"](k, s * x, y, z + R * 2.45 + doll["GAP"], R, R * .8, "yellow", .04)
