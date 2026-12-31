"""A big round eyespot on each upper wing."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x, v, r = W["EYE"]
    W["fill"](k, "purple", W["EYESPOT"])
    for side in (-1, 1):
        W["cut"](k, "white", W["oval"](x, v, r * .74, r * .74), 0, .15, side)
        W["cut"](k, "purple", W["oval"](x, v, r * .44, r * .44), 0, .18, side)
        W["cut"](k, "white", W["oval"](x - .16, v + .2, .16, .16, n=10), 0, .21, side)
