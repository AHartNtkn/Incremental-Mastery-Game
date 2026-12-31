"""Perimeter of a rectangle: a planter-box house whose rim a snail walks the whole way round, long side, short side,
long side, short side."""
import math

H = 2.6            # the top of the walk round the roof
X, D = 3.1, 4.4    # half the width, and the depth


def draw(k):
    # the planter box is the house
    k.box("lightwood", 0, 0, 0, 2 * X, D, H - .3)
    k.box("cream", 0, -.14, H - .3, 2 * X + .1, D + .14, .2)
    # the walk round its rim, and the lawn it goes round
    k.box("soil", 0, -.1, H - .1, 2 * X, D + .1, .1)
    k.box("lightleaf", 0, 1.0, H, 2 * X - 1.7, D - 1.85, .08)
    # the snail's trail: from the far right corner down the right side, along the front, up the left side, along the back
    for x0, y0, x1, y1 in ((2.65, 3.9, 2.65, .42), (2.65, .42, -2.65, .42), (-2.65, .42, -2.65, 3.9), (-2.65, 3.9, -2.2, 3.9)):
        trail(k, x0, y0, x1, y1)
    # a round pot turret at each corner
    for y in (D - .2, .25):
        for x in (-X, X):
            k.cyl("terracotta", x, y, 0, .42, H + .1)
            k.cyl("cream", x, y, H - .3, .5, .2)
            k.cyl("terracotta", x, y, H + .1, .55, .35)
            k.cyl("soil", x, y, H + .45, .42, .04)
            k.ball("leaf", x, y, H + .72, .44)
            k.ball("lightleaf", x - .15, y - .18, H + .92, .25)
    k.door(0, 0, w=1.2, h=1.7, mat="green")
    k.disc("pink", 0, -.24, 1.15, .3, .1)    # a snail shell for a knocker
    k.disc("purple", .04, -.28, 1.13, .15, .1)
    for x in (-2.0, 2.0):
        k.window(x, 0, .8, .9, .9)
    snail(k, -1.3, 4.0, H)


def trail(k, x0, y0, x1, y1):
    """A shining wet line that wavers as a snail does."""
    length = abs(x1 - x0) + abs(y1 - y0)
    n = int(length / .08)
    for i in range(n + 1):
        t = i / n
        w = .05 * math.sin(t * length * 3.5)
        x, y = x0 + (x1 - x0) * t + (w if x0 == x1 else 0), y0 + (y1 - y0) * t + (w if y0 == y1 else 0)
        k.ball("white", x, y, H - .04, .13, .6)


def snail(k, x, y, z):
    """On the far side of the walk, heading right, its trail behind it."""
    for i in range(9):   # foot
        k.ball("bread", x - 1.3 + i * .3, y, z + .18, .3, .8)
    k.ball("bread", x + 1.4, y - .05, z + .55, .48)
    k.ball("bread", x + 1.62, y - .15, z + 1.15, .62)   # its head
    for dx in (-.32, .4):   # eyes on stalks
        k.box("bread", x + 1.62 + dx, y - .1, z + 1.55, .16, .16, .55)
        k.ball("white", x + 1.62 + dx, y - .15, z + 2.3, .33)
        k.ball("black", x + 1.68 + dx, y - .46, z + 2.42, .16)
    k.box("black", x + 1.8, y - .82, z + .92, .34, .06, .1, no_shadow=True)   # its smile
    k.ball("pink", x + 2.06, y - .7, z + 1.16, .15)   # a rosy cheek
    cx, cz = x - .22, z + 1.3
    k.disc("purple", cx, y - .35, cz, 1.12, .7)
    for j, (mat, r, dx, dz) in enumerate((("pink", .86, .07, -.05), ("purple", .61, .14, -.09), ("pink", .38, .09, -.04), ("purple", .17, .05, 0))):
        k.disc(mat, cx + dx, y - .45 - .08 * j, cz + dz, r, .2)
