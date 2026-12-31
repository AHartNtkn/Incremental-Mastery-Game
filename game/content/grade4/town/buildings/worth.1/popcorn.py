"""A popcorn cart, heaped high."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))

def draw(k):
    x, y = -3.15, -1.9
    k.box("red", x, y, .2, 1.5, .5, .7)
    for dx in (-.4, 0, .4):
        k.box("cream", x + dx, y - .05, .3, .18, .05, .55)
    for dx, z, r in ((-.45, 1.0, .3), (0, 1.02, .34), (.45, 1.0, .3), (-.22, 1.25, .26), (.22, 1.25, .26)):
        k.ball("cheese", x + dx, y + .3, z, r)
    for dx in (-.55, .55):
        k.disc("black", x + dx, y - .06, .22, .22, .1)
