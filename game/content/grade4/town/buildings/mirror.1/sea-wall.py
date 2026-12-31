"""The sea behind the crab: pale blue tiles up to a row of foaming waves."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    Z0, EDGE = S["Z0"], S["EDGE"]
    k.box("bluechalk", 0, .1, Z0, 7.9, .5, EDGE - Z0)
    for i in range(9):
        x = -3.5 + i * .875
        k.disc("bluechalk", x, .12, EDGE, .45, .45, no_shadow=True)
        k.disc("white", x, .11, EDGE + .12, .22, .2, no_shadow=True)
