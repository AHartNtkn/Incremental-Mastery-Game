"""A wing on the left where the toffee is boiled, with a striped chimney."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = -2.75
    k.box("ham", x, 0, 0, 1.48, 2.2, 1.9)
    k.box("white", x - .03, -.1, 1.9, 1.58, 2.4, .22)
    k.box("teal", x, .1, 2.12, 1.34, 2.0, .06)
    k.window(x, 0, .5, .8, .9)
    for i in range(4):
        k.cyl("white" if i % 2 else "red", x - .25, 1.3, 2.15 + i * .24, .26, .24)
    k.cyl("cocoa", x - .25, 1.3, 3.11, .32, .14)
