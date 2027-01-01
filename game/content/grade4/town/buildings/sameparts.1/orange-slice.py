"""A slice of orange stuck on the jar's brim."""
import math
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("smoothie.py")))


def draw(k):
    x, z = -1.45, S["TOP"] + .1
    k.disc("orange", x, -.28, z, .76, .16, colour="#ffa050", no_shadow=True)
    k.disc("white", x, -.32, z, .59, .1, no_shadow=True)
    k.disc("yellow", x, -.36, z, .48, .1, colour="#ffe000", no_shadow=True)
    for a in (90, 30, -30):
        c, s = math.cos(math.radians(a)) * .46, math.sin(math.radians(a)) * .46
        k.leaning("white", x - c, z - s, x + c, z + s, -.42, .12, .1, no_shadow=True)
