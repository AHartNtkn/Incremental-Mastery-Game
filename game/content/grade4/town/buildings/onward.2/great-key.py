"""The iron key becomes the great gold one: thick, toothed and three-lobed, with a dark edge."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


GOLD, EDGE = "#fff000", "#4e2c2f"


def gold(k, x, z, w, h, y):
    k.box("lamp", x, y, z, w, .3, h, colour=GOLD)
    k.box("brass", x, y + .1, z - .08, w + .2, .22, h + .12, colour=EDGE)


def coin(k, x, z, r, y):
    k.disc("lamp", x, y, z, r, .3, colour=GOLD)
    k.disc("brass", x, y + .1, z, r + .1, .22, colour=EDGE)


def draw(k):
    y, bow = B["KEY_Y"] - .06, B["BOW"]
    gold(k, -.25, B["SHOP_H"], .65, 2.8, y)
    for z, w, h in ((3.85, 1.12, .55), (4.75, .65, .4), (5.45, 1.12, .55)):
        gold(k, .02 + w / 2, z, w, h, y)
    for x, z in ((-1.08, bow - .65), (1.08, bow - .65), (0, bow + 1.3)):
        coin(k, x, z, .55, y)
        k.disc("brass", x, y - .06, z, .2, .08)
    coin(k, 0, bow, 1.27, y - .03)
    B["key_board"](k, y - .03)
