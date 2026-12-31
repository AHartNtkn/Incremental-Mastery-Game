"""Red tiles climbing the front of the shop's roof, above a brass gutter."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    f, h, w = B["FRONT"], B["SHOP_H"], B["SHOP_W"]
    k.box("brass", 0, f - .1, h, w, .12, .16)
    for i in range(4):
        k.box("red", 0, f + .02 + .3 * i, h, w, .34, .12 + .07 * i)
        for j in range(5):
            k.box("cream", -w / 2 + .45 + .58 * j - .14 * (i % 2), f + .02 + .3 * i, h + .12 + .07 * i, .09, .28, .03)
