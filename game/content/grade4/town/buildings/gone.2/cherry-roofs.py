"""Cherry-red roofs, with a cream trim, on all four cars."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x, z in W["places"]():
        W["round_face"](k, "red", x, W["CAR"] - .2, z - .4, 1.11, lowest=0, tall=.85, colour="#ff7a66")
        k.box("cream", x, W["CAR"] - .3, z - .42, 2.4, .1, .2)
