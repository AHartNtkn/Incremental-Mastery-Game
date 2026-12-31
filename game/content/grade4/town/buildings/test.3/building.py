"""An ice-cream stand: a number goes into a funnel, and three cones of three scoops stand on its wooden deck."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("pink", 0, 0, 0, 3.4, 1.2, 2.15)
    k.door(0, 0, mat="teal")
    for x in (-4.0, 4.0):
        k.box("wood", x, .1, 0, .28, .3, 2.15)
    k.box("white", 0, -.5, 2.15, 8.6, 1.7, .25)
    P["cones"](k)
    # a small funnel on a tall pipe
    k.cyl("metal", 0, 1.15, 2.4, .3, 5.8)
    front = P["front"]
    front(k, "teal", .7, .8, 8.0, 8.9, .3, 1.18)
    front(k, "teal", .7, .8, 8.9, 10.0, 1.18, 1.18)
    k.box("teal", 0, .68, 8.6, 2.36, .12, 1.45, text="423", ink="white", letter=2)
    k.box("white", 0, .7, 10.0, 2.5, .8, .15)
