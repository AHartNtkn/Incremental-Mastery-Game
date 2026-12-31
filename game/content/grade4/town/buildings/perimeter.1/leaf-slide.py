"""Leaf Slide: one giant leaf from the roof corner right out to the grass."""
import math


def draw(k):
    (x0, z0), (x1, z1) = (-3.25, 3.05), (-5.3, .35)
    for i in range(44):   # the blade, broad in the middle and pointed at both ends
        t = i / 43
        r = .18 + .42 * math.sin(math.pi * (.08 + .84 * t))
        k.ball("lightleaf", x0 + (x1 - x0) * t, 1.6, z0 + (z1 - z0) * t, r, .7)
    k.leaning("cream", x0, z0 + .24, x1, z1 + .24, .9, .12, .3)   # its midrib
    k.ball("lightleaf", -5.45, 1.5, .26, .4, .5)                   # the curled tip
    k.cyl("leaf", -3.25, 1.3, 3.0, .13, .75)                       # its stalk, to hold on by
    k.ball("leaf", -3.25, 1.3, 3.85, .27)
