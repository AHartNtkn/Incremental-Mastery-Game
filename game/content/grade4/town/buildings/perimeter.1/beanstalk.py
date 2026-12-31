"""Beanstalk: a white trellis, ruled in rectangles, that a bean has climbed to the very top."""
import math

LIFE = dict(does="pick beans", at=(4.15, 1.4, 0), face="back")


def draw(k):
    x, y = 4.05, 2.5
    k.box("terracotta", x, y - .2, 0, .95, .8, .6)
    for dx in (-.4, .4):
        k.box("white", x + dx, y + .2, .5, .14, .12, 6.6)
    for z in (1.6, 2.9, 4.2, 5.5, 6.95):
        k.box("white", x, y + .18, z, .94, .12, .14)
    for i in range(34):
        z = .65 + i * .2
        k.ball("leaf", x + .3 * math.sin(i * .75), y, z, .13)
        if i % 4 == 1:
            k.ball("lightleaf" if i % 8 == 1 else "leaf", x + (.3 if i % 8 == 1 else -.3), y - .1, z, .34, .7)
    for dx, z in ((.2, 2.2), (-.22, 3.5), (.18, 4.85), (-.15, 6.1)):   # the beans
        k.box("yellow", x + dx, y - .45, z, .18, .14, .7)
    k.ball("pink", x, y, 7.45, .36)
    k.ball("yellow", x, y - .3, 7.55, .17)
    for s in k.solids:   # no shadow: it would repaint the upgrades beside it, whichever was bought first
        if s["tag"] == k.tag:
            s["no_shadow"] = True
