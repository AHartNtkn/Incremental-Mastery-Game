"""Picking Tree: apples that are still there, and chalk rings where the picked ones hung."""
LIFE = dict(does="pick apples", at=(-3.15, -.15, 0), face="left")


def draw(k):
    x, y = -3.8, 1.1
    k.cyl("wood", x, y, 0, .26, 2.8)
    k.ball("leaf", x, y, 3.45, .85, 1.15)
    k.ball("lightleaf", x - .1, y - .15, 4.75, .72)
    for dx, z in ((-.42, 3.75), (.38, 4.2), (-.15, 5.35)):
        k.ball("apple", x + dx, y - .95, z, .27)
    for dx, z, inside in ((.2, 3.35, "leaf"), (-.28, 4.6, "lightleaf")):    # picked
        k.disc("chalk", x + dx, y - 1.0, z, .38, .06)
        k.disc(inside, x + dx, y - 1.04, z, .2, .06)
