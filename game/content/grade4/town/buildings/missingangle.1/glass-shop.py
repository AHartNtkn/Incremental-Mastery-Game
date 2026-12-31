"""The glass shop: a wing with a tall window full of coloured panes."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x = -3.95
    k.box("purple", x, 0, 0, 1.7, 2.2, 2.3)
    k.gable(H["ROOF"], x, -.2, 2.3, 1.95, 2.4, 1.5)
    k.box("white", x, -.24, 2.25, 1.95, .1, .16, no_shadow=True)
    k.box("white", x, -.08, .3, 1.3, .1, 1.75, no_shadow=True)
    for i, row in enumerate((("teal", "yellow"), ("pink", "blue"), ("yellow", "teal"))):
        for j, mat in enumerate(row):
            k.box(mat, x - .28 + .56 * j, -.14, .4 + .54 * i, .48, .08, .46, no_shadow=True)
    k.disc("yellow", x, -.24, 2.95, .34, .1, no_shadow=True)
