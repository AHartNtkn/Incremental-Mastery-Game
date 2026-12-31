"""A big round window in each lower wing."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x, v, r = W["ROUND"]
    W["fill"](k, "cream", W["WINDOW"])
    for side in (-1, 1):
        cut = lambda mat, pts, front: W["cut"](k, mat, pts, 0, front, side)
        cut("window", W["oval"](x, v, r * .74, r * .74), .16)
        cut("cream", [(x - .06, v - .56), (x + .06, v - .56), (x - .06, v + .56), (x + .06, v + .56)], .19)
        cut("cream", [(x - .56, v - .06), (x + .56, v - .06), (x - .56, v + .06), (x + .56, v + .06)], .19)
