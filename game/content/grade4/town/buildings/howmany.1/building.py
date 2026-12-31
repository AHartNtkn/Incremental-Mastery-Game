"""The duck counter's first day: a small house with a duck stream on its roof, and a little clicker that has counted the three yellow ducks."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("teal", 0, 0, 0, 6.2, 2.8, 2.8)
    k.box("cream", 0, -.04, 2.68, 6.4, 2.9, .18)
    k.box("lightwood", 0, -.02, 2.84, 6.3, 2.9, .04)
    k.door(0, 0)
    k.windows(P["WINDOWS"], 0, .8, .7, .9)
    # the stream the ducks paddle along
    k.box("wood", 0, -.95, 2.8, 7.2, 1.3, .1)
    k.box("water", 0, -.9, 2.86, 7.1, 1.3, .1)
    for x, mat in ((-2.9, "yellow"), (-1.45, "pink"), (0, "yellow"), (2.9, "yellow")):
        P["duck"](k, x, mat)
    k.box("wood", 0, -1.04, 2.74, 7.2, .14, .34)
    # a little clicker on a post
    cz = 6.7
    k.box("metal", 0, .7, 2.9, 1.3, .8, cz - 4.4)
    k.disc("metal", 0, .6, cz, 2.0, 1.0)
    k.disc("white", 0, .5, cz, 1.72, .1)
    P["three"](k, cz, 2.0, 3.0)
    k.cyl("metal", 0, 1.1, cz + 1.8, .3, .6)
    k.cyl("red", 0, 1.1, cz + 2.3, .65, .4)
