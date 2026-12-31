"""A striped chimney in a tiled back corner of the roof."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    h, f = B["SHOP_H"], B["FRONT"]
    for i in range(4):   # the back left of the roof gets its tiles too
        k.box("red", -1.08, f + 1.6 + .22 * i, h, .74, .25, .33 - .05 * i)
        k.box("cream", -1.22 + .2 * (i % 2), f + 1.6 + .22 * i, h + .33 - .05 * i, .09, .2, .03)
    k.box("red", -1.08, 1.75, h, .7, .5, 1.45)
    for z in (.65, 1.05):
        k.box("cream", -1.08, 1.72, h + z, .74, .56, .14)
    k.box("black", -1.08, 1.7, h + 1.45, .74, .6, .22)
