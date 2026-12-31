"""The helicopter's stripes, golden rotor tips and spinning tail rotor."""
from pathlib import Path
import runpy
B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    Y, Z, q = B["Y"], B["Z"], dict(no_shadow=True)
    k.box("white", -.55, Y - 1.12, Z - .55, 1.9, .16, .24, **q)
    k.box("white", 2.1, Y - .5, Z + .22, 2.0, .14, .17, **q)
    for x in (-3.0, 2.3):
        k.box("yellow", x, Y - .24, Z + 1.51, .6, .36, .23, **q)
    k.disc("white", 3.45, Y - .75, Z + .35, .55, .1, **q)
    k.disc("red", 3.45, Y - .8, Z + .35, .4, .1, **q)
    for w, h in ((1.0, .18), (.18, 1.0)):
        k.box("white", 3.45, Y - .86, Z + .35 - h / 2, w, .06, h, **q)
    k.ball("yellow", -2.15, Y - .2, Z - .15, .2, **q)
