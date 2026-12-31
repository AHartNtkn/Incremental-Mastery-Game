"""The bottom of the flask turns teal, with round windows and a striped awning over the door."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    R, CY, front = B["radius"], B["CY"], B["front"]
    k.cone("teal", 0, CY, .65, R(.65) + .003, R(1.75) + .003, 1.1)
    for s in (-1, 1):
        x = s * 1.65
        y = front(x, 1.05) - .1
        k.disc("cream", x, y - .15, 1.1, .5, .4)
        k.disc("window", x, y - .22, 1.1, .35, .2)
    k.awning(0, -.15, 2.3, 2.2, a="orange", b="white", d=.45)
