"""A red paper lantern, glowing, at each corner of the camp."""
import runpy
from pathlib import Path

T = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for x in (-4.55, 4.55):
        k.cyl("darkwood", x, -1.25, 0, .34, .18)
        k.cyl("black", x, -1.25, .18, .1, .35)
        k.ball("red", x, -1.25, .92, .4, 1.1)
        k.ball("lamp", x, -1.55, .92, .2, 1.3, no_shadow=True)
        k.cyl("black", x, -1.25, 1.3, .2, .14)
