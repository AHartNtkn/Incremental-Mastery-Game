"""Least common multiple: a clock shop shaped like a cuckoo clock. A cog of 8 teeth turns a cog of 12, and the two halves of the
heart come together again only when 24 teeth have gone by. On the first day it is bare wood under a plain tin roof."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    half, wall, peak = P["HALF"], P["WALL"], P["PEAK"]
    # the house: bare planks, with a darker board wainscot
    k.box("tape", 0, 0, 0, 2 * half, 2.6, wall)
    k.gable("tape", 0, 0, wall, 2 * half, 2.6, peak - wall - .2)
    k.box("card", 0, -.02, 0, 2 * half, .1, 1.82)
    k.box("cream", 0, -.05, 1.82, 2 * half, .1, .12)
    for side in (-1, 1):
        x, z = P["along"](side, 0)
        k.leaning("metal", x, z, 0, peak + .1, -.42, .65, 3.12)
    # the cuckoo's door, shut, and its perch
    z = P["DOOR"]
    k.box("cream", 0, -.1, z - .6, 1.6, .12, 1.25)
    for side in (-1, 1):
        k.box("red", side * .33, -.18, z - .5, .62, .1, 1.05)
    k.box("cream", 0, -.65, z - .75, 1.8, .55, .16)
    # the two cogs, plain wood
    P["cog"](k, P["SMALL"], "bread", -.47)
    P["cog"](k, P["BIG"], "wood")
    k.door(0, 0, h=1.7)
    for side in (-1, 1):
        k.window(side * 2.5, 0, .45, 1.2, 1.2)
