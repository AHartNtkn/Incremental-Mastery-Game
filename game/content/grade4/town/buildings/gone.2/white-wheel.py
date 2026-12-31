"""The wheel is painted: two bright blue rails round the pale rim, and four more spokes."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    R, Y, CZ = W["R"], W["Y"], W["CZ"]
    for deg in (0, 90, 180, 270):
        x, z = W["at"](deg, R - .33)
        k.leaning("blue", 0, CZ, x, z, Y + .12, .26, .2)
    W["ring"](k, "blue", R + .33, .26, Y, .2)
    W["ring"](k, "blue", R - .33, .26, Y, .2)
    for deg in W["ANGLES"]:
        x, z = W["at"](deg, R - .33)
        k.leaning("blue", 0, CZ, x, z, Y + .1, .26, .2)
