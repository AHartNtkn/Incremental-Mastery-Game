"""Cream straps that make the three big crates look grand."""
import math

HIGH, EDGE, W, RISE = 5.6, -.2, .65, .5   # the tower's top, where the stairs start, and each tread


def draw(k):
    z = HIGH + .3
    for x in (-4.38, -3.1):
        k.leaning("cream", x - .38, z + .15, x + .38, z + .9, .24, .24, .06)
        for side in (-1, 1):
            k.box("cream", x + side * .46, .22, z, .24, .08, 1.0)
        k.box("cream", x, .22, z, 1.15, .08, .2)
    cx, cz, a = -1.6, HIGH + 1.55, -.62
    p = lambda u, v: (cx + u * math.cos(a) - v * math.sin(a), cz + u * math.sin(a) + v * math.cos(a))
    for u0, v0, u1, v1 in ((-.95, .75, .85, .75), (-.95, -.75, .85, -.75), (-.8, -.9, -.8, .9)):
        k.leaning("cream", *p(u0, v0), *p(u1, v1), .08, .16, .08)
