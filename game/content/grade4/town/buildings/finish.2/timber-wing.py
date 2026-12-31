"""The right wing: the timber shed, with its big sliding barn door."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = (B["HALF"] + 4.9) / 2
    k.box("teal", x, .02, 0, 4.9 - B["HALF"], 4.5, B["EAVE"])
    k.box("cream", x, -.02, B["EAVE"] - .14, 4.9 - B["HALF"], .06, .14)
    k.box("black", x, -.08, 2.25, 2.3, .1, .14)
    k.box("lightwood", x, -.12, 0, 1.9, .1, 2.25)
    for z in (0, 2.05):
        k.box("darkwood", x, -.16, z, 1.9, .06, .2)
    k.leaning("darkwood", x - .85, .2, x + .85, 2.05, -.17, .22, .06)
    k.leaning("darkwood", x - .85, 2.05, x + .85, .2, -.17, .22, .06)
