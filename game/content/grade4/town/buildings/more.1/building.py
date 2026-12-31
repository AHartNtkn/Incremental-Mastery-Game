"""Go on to the next digit: a little red typewriter to live in. The 8 on its paper is done, the mark has hopped on to the 5,
and the 2 is still waiting."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("red", 0, 0, 0, 5.6, 1.0, 2.5, colour=P["FACE"])
    k.door(0, 0, 0)
    for x in (-1.9, 1.9):
        k.window(x, 0, .65, 1.2, 1.15)

    # the two steps of the keyboard, with small plain keys
    k.box("red", 0, 1.0, 0, 5.6, .9, 2.6, colour=P["STEP"])
    k.box("red", 0, 1.9, 0, 5.6, .8, 3.3, colour=P["STEP"])
    for y, z, xs in ((1.25, 2.6, (-1.8, -.6, .6, 1.8)), (2.25, 3.3, (-1.2, 0, 1.2))):
        for x in xs:
            k.cyl("black", x, y, z, .38, .25)
            k.cyl("metal", x, y, z + .25, .24, .06)

    k.box("red", 0, 2.7, 0, 5.6, 1.3, 4.5, colour=P["FACE"])
    k.rod("metal", 0, 3.0, 5.1, .52, 5.6)
    for x in (-2.95, 2.95):
        k.rod("black", x, 3.0, 5.1, .6, .4)

    P["paper"](k, 3.78, 3.6, 4.5, 7.3, 2, 1.05, 5.55, .9, 1.5)

    # a small hop from the 8 to the 5
    def red(x, z, w, h):
        k.box("red", x, 3.74, z, w, .04, h, colour=P["FACE"], no_shadow=True)
    red(-.95, 7.3, .3, .65)
    red(-.5, 7.7, 1.2, .3)
    red(0, 7.6, .3, .2)
    for i, w in enumerate((.8, .5, .2)):
        red(0, 7.48 - i * .14, w, .15)
