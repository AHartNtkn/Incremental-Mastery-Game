"""The wheel is painted: two white rails round the old wooden rim, and four more spokes."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    R, Y, CZ = W["R"], W["Y"], W["CZ"]
    for deg in (0, 90, 180, 270):
        x, z = W["at"](deg, R - .42)
        k.leaning("chalk", 0, CZ, x, z, Y + .12, .26, .2)
    W["ring"](k, "chalk", R + .42, .22, Y, .2)
    W["ring"](k, "chalk", R - .42, .22, Y, .2)
    for deg in W["ANGLES"]:
        x, z = W["at"](deg, R - .42)
        k.leaning("chalk", 0, CZ, x, z, Y + .1, .26, .2)
