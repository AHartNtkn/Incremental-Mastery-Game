"""The downstairs walls painted teal, round the door and the windows."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    left, right = B["PAINT_X"]
    top = B["H1"] - .2

    def paint(a, b, z0, z1):
        k.box("teal", (a + b) / 2, -.04, z0, b - a, .04, z1 - z0, no_shadow=True)

    paint(left, right, 0, .34)
    paint(left, right, 1.8, top)
    for a, b in ((left, -3.1), (-1.0, -.86), (.86, 1.0), (3.1, right)):
        paint(a, b, .34, 1.8)
