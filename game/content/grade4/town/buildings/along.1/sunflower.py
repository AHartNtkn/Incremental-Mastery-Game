"""A giant sunflower growing up over the roof."""
import math


def draw(k):
    x, y, z = 3.3, 3.2, 7.6
    k.box("leaf", x, y, 4.95, .26, .2, z - 4.95)
    for dx in (-.42, .42):
        k.ball("lightleaf", x + dx, y - .1, 6.2 + dx * .5, .36)
    for i in range(10):
        a = math.tau * i / 10
        k.ball("cheese", x + .66 * math.cos(a), y - .3, z + .7 * math.sin(a), .34)
    k.ball("cocoa", x, y - .7, z, .52)
