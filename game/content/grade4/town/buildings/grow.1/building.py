"""Keep adding the same amount: a flower pot house, its bare stem tied in red at equal steps, the first leaves out."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["pot"](k, 0, 0, 0, 1.6, 2.22, 3.5, 2.26, .75, 1.0)
    k.door(0, -.04, w=1.2, h=1.8, mat="green")
    for x in (-1.25, 1.25):
        k.window(x, -.04, .72, .55, .8)
    k.cyl("leaf", 0, .55, 4.2, .22, P["TOP"] + .8 - 4.2)
    for side in (-1, 1):
        P["leaf"](k, side, side * .25, P["FIRST"], .15, 1.05, .75, "lettuce", "lightleaf")
    for n in range(3):
        k.box("red", 0, .1, P["FIRST"] + n * P["STEP"] - .2, .62, .2, .36)
    k.ball("leaf", 0, .5, P["TOP"] + .8, .34)
    k.ball("pink", 0, .42, P["TOP"] + 1.0, .28)
