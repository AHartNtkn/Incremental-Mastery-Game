"""The rack of spare glass, tall coloured sheets waiting their turn."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x = -3.95
    k.box("darkwood", x, -1.95, 0, 1.75, .75, .2)
    for side in (-.82, .82):
        k.box("darkwood", x + side, -1.75, 0, .14, .2, 1.1)
    for i, (mat, h) in enumerate((("teal", 1.55), ("pink", 1.25), ("yellow", .95))):
        left = x - .46 + .46 * i
        k.box("white", left, -1.62 - .12 * i, .2, .58, .1, h - .2)
        k.box(mat, left, -1.68 - .12 * i, .2, .44, .1, h - .34)
