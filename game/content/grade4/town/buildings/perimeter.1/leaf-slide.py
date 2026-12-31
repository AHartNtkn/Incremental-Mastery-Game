"""Leaf Slide: one giant leaf from the roof corner down to the grass."""
import math

LIFE = dict(does="slide", at=(-4.25, -.7, 0), face="front")


def draw(k):
    (x0, z0), (x1, z1) = (-2.9, 3.0), (-4.2, .3)
    for i in range(30):   # the blade, broad in the middle and pointed at both ends
        t = i / 29
        r = .16 + .36 * math.sin(math.pi * (.08 + .84 * t))
        x, z = x0 + (x1 - x0) * t, z0 + (z1 - z0) * t
        k.ball("lightleaf", x, -.25, z, r, .7)
    k.leaning("cream", x0, z0 + .2, x1, z1 + .2, -.85, .12, .3)   # its midrib
    k.ball("lightleaf", -4.3, -.3, .22, .36, .5)                  # the curled tip
    k.cyl("leaf", -2.9, -.3, 3.0, .12, .7)                        # its stalk, to hold on by
    k.ball("leaf", -2.9, -.3, 3.75, .24)
    for s in k.solids:   # no shadow: it would repaint the upgrades beside it, whichever was bought first
        if s["tag"] == k.tag:
            s["no_shadow"] = True
