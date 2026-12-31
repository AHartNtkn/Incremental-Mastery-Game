"""A running wheel for the mouse, and for anyone else."""
import math


def draw(k):
    x, y, z = 2.75, -1.72, .98
    k.box("purple", x, y + .3, 0, 1.3, .35, .2)
    k.disc("orange", x, y, z, .86, .35)
    k.disc("navy", x, y - .05, z, .63, .1, no_shadow=True)
    for i in range(3):
        a = i * math.pi / 3 + .25
        c, s = math.cos(a) * .66, math.sin(a) * .66
        k.leaning("cream", x - c, z - s, x + c, z + s, y - .1, .12, .05, no_shadow=True)
    k.disc("red", x, y - .18, z, .2, .1)
