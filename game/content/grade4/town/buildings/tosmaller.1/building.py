"""The weigh house's first day: a little purple house holding up an iron balance, two big weights in one pan and eight little ones,
just as heavy, in the other."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))
Y, LOW, BEAM, PAN = P["Y"], P["LOW"], P["BEAM"], P["PAN"]


def draw(k):
    k.box("purple", 0, 0, 0, 4.4, 2.0, 2.45)
    k.box("cream", 0, -.06, 2.4, 4.7, 2.12, .22)
    k.door(0, 0)
    for x in (-1.5, 1.5):
        k.window(x, 0, .7, .8, .9)

    k.box("purple", 0, .15, 2.62, 4.1, 1.7, .08)
    k.box("darkwood", 0, 1.35, 2.7, 1.3, .65, .3)
    k.box("wood", 0, Y, 2.9, .6, .5, 6.25)       # the post
    k.box("metal", -.85, Y - .1, BEAM, 1.7, .5, .45)
    k.box("metal", .85, Y - .1, BEAM, 1.7, .5, .45)
    k.disc("metal", 0, Y - .2, BEAM + .2, .8, .2)
    k.disc("red", 0, Y - .28, BEAM + .2, .25, .1)
    for s in P["SIDES"]:
        P["arm"](k, s, "metal")
        P["chains"](k, s, "metal")
        P["pan"](k, s, "metal")
    for x in (-4.1, -2.6):
        P["weight"](k, "red", x, 1.4, LOW + .24, .66, .8, .36)
    for i in range(4):
        x = PAN - 1.14 + i * .76
        P["weight"](k, "teal", x, 1.2, LOW + .24, .27, .45, .22)
        P["weight"](k, "teal", x, 1.95, LOW + .8, .27, .45, .22)
