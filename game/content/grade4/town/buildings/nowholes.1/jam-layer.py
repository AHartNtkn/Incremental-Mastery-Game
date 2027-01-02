"""Jam and cream through the middle of the cake."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    W = 4 * B["CW"]
    k.box("red", 0, B["FRONT"] - .04, B["TOP"] + .22, W, .04, .34)
    k.box("white", 0, B["FRONT"] - .04, B["TOP"] + .56, W, .04, .2)
    for x in B["XS"][:3]:
        k.box("crust", x + B["CW"] / 2, B["FRONT"] - .06, B["TOP"] + .22, .13, .02, .54)
