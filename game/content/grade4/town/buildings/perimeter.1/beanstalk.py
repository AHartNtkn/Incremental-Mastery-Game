"""Beanstalk: a white trellis, ruled in rectangles, standing clear of the house, that a bean has climbed to the top."""
import math


def draw(k):
    x, y = 5.05, 4.8
    k.box("terracotta", x, y - .3, 0, 1.3, .9, .7)
    k.box("cream", x, y - .34, .6, 1.4, .98, .14)
    for dx in (-.6, .6):
        k.box("white", x + dx, y + .2, .6, .16, .12, 6.7)
    for z in (1.8, 3.15, 4.5, 5.85, 7.15):
        k.box("white", x, y + .18, z, 1.36, .12, .16)
    for i in range(34):
        z = .8 + i * .2
        k.ball("leaf", x + .42 * math.sin(i * .75), y, z, .15)
        if i % 4 == 1:
            k.ball("lightleaf" if i % 8 == 1 else "leaf", x + (.45 if i % 8 == 1 else -.45), y - .1, z, .42, .7)
    for dx, z in ((.3, 2.2), (-.32, 3.55), (.28, 4.9), (-.25, 6.2)):   # the beans
        k.box("yellow", x + dx, y - .5, z, .22, .14, .8)
    k.ball("pink", x, y, 7.6, .42)
    k.ball("yellow", x, y - .34, 7.72, .2)
