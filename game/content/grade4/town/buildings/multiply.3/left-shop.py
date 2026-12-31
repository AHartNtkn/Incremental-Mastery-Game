"""The left shop window: painted wall, striped awning, flower box."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    a, b = -4.8, -2.0
    x = (a + b) / 2
    k.box("cream", x, -.04, 0, b - a, .04, B["WALL"])
    k.window(x, -.04, .8, 1.7, 1.25)
    k.awning(x, -.12, 2.67, 2.3, "red", "white", .45)
    k.box("terracotta", x, -.52, .55, 1.9, .42, .42)
    for i, mat in enumerate(("pink", "yellow", "red", "yellow", "pink")):
        k.ball(mat, x - .68 + .34 * i, -.42, 1.15, .2)
