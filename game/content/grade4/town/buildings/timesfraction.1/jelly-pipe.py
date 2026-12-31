"""A glass pipe full of jelly, with a brass tap, at the right end."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    x = 5.55
    k.cyl("green", x, .1, 0, .28, 2.4, colour="#d8ff90")
    for z in (0, 1.55, 2.05):
        k.cyl("brass", x, .1, z, .42, .26)
    k.cone("brass", x, .1, 2.4, .2, .44, .6)
    k.ball("green", x, .1, 3.0, .26, colour="#d8ff90")
    for dx, z in ((-.08, .5), (.1, .7), (-.06, 1.9)):
        k.box("white", x + dx, -.26, z, .14, .06, .16, colour="#ffffff", no_shadow=True)
    # its tap, with a red wheel
    k.box("brass", x - .25, -.4, 1.05, .6, .3, .24)
    k.box("brass", x - .5, -.45, .8, .16, .3, .3)
    k.ball("red", x - .1, -.45, 1.55, .26)
