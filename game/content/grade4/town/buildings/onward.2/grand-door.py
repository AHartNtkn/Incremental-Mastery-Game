"""The door gets two brass pillars, a gold lintel and a keyhole of its own."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    f = B["FRONT"] - .1
    k.box("darkwood", 0, f - .12, 0, 1.3, .1, 1.75)
    k.box("black", 0, f - .16, 0, .1, .06, 1.75)
    k.disc("yellow", 0, f - .2, 1.15, .27, .06)
    k.disc("black", 0, f - .24, 1.22, .1, .05)
    k.box("black", 0, f - .24, .95, .1, .05, .25)
    for x in (-.82, .82):
        k.box("brass", x, f - .2, 0, .32, .3, 1.75)
        k.box("brass", x, f - .24, 0, .44, .34, .22)
    k.box("yellow", 0, f - .24, 1.75, 2.06, .34, .3)
