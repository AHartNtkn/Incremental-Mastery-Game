"""Perimeter of a rectangle: a walled window-box garden whose border a snail walks the whole way round, long side, short
side, long side, short side."""
import math

H = 2.6      # the top of the walls, where the walk is
X, D = 3.6, 4.5   # half the width, and the depth


def draw(k):
    # the planter box is the house
    k.box("lightwood", 0, 0, 0, 2 * X, D, H - .3)
    k.box("cream", 0, -.14, H - .3, 2 * X + .1, D + .14, .2)
    # the walk round its rim, and the lawn it goes round
    k.box("soil", 0, -.1, H - .1, 2 * X, D + .1, .1)
    k.box("lightleaf", 0, 1.05, H, 2 * X - 2, D - 2.05, .08)
    # the snail's trail: it set out by the far right tower and has been along the right side, the front, the left side
    # and most of the back: long side, short side, long side, short side
    for x0, y0, x1, y1 in ((2.95, 3.85, 2.95, .45), (2.95, .45, -2.95, .45), (-2.95, .45, -2.95, 3.85), (-2.95, 3.85, -1.9, 3.85)):
        trail(k, x0, y0, x1, y1)
    # the border: the two long sides alike, and the two short sides alike
    for i in range(7):
        for y in (1.2, 3.05):
            flower(k, -2.1 + i * .7, y, "pink")
    for i in range(2):
        for x in (-2.1, 2.1):
            flower(k, x, 1.82 + i * .62, "yellow")
    # a round tower at each corner, a potted bush on it
    for y in (D - .2, .25):
        for x in (-X, X):
            k.cyl("terracotta", x, y, 0, .55, H + .2)
            k.cyl("cream", x, y, H - .3, .62, .2)
            k.cyl("terracotta", x, y, H + .2, .72, .35)
            k.cyl("soil", x, y, H + .55, .55, .04)
            k.ball("leaf", x, y, H + .85, .55)
            k.ball("lightleaf", x - .18, y - .22, H + 1.1, .3)
    k.door(0, 0, w=1.2, h=1.7, mat="green")
    for x in (-1.95, 1.95):
        k.window(x, 0, .8, 1, .9)
    snail(k, -.9, 4.0, H)


def trail(k, x0, y0, x1, y1):
    """A shining wet line that wavers as a snail does."""
    length = abs(x1 - x0) + abs(y1 - y0)
    n = int(length / .08)
    for i in range(n + 1):
        t = i / n
        w = .07 * math.sin(t * length * 3.5)
        x, y = x0 + (x1 - x0) * t + (w if x0 == x1 else 0), y0 + (y1 - y0) * t + (w if y0 == y1 else 0)
        k.ball("white", x, y, H - .04, .15, .6)


def flower(k, x, y, mat):
    k.ball("leaf", x, y, H + .15, .28)
    k.ball(mat, x, y - .08, H + .42, .22)


def snail(k, x, y, z):
    """On the far side of the walk, heading right, its trail behind it and round the corner it came by."""
    for i in range(9):   # foot
        k.ball("bread", x - 1.3 + i * .32, y, z + .2, .32, .8)
    k.ball("bread", x + 1.55, y - .05, z + .55, .48)
    k.ball("bread", x + 1.72, y - .1, z + 1.05, .52)
    for dx in (-.3, .36):   # eyes on stalks
        k.box("bread", x + 1.72 + dx, y - .1, z + 1.35, .14, .14, .7)
        k.ball("white", x + 1.72 + dx, y - .1, z + 2.15, .27)
        k.ball("black", x + 1.76 + dx, y - .34, z + 2.34, .14)
    k.ball("pink", x + 1.98, y - .62, z + .92, .14)   # a rosy cheek
    cx, cz = x - .25, z + 1.45
    k.disc("purple", cx, y - .35, cz, 1.25, .7)
    for j, (mat, r, dx, dz) in enumerate((("pink", .95, .08, -.06), ("purple", .68, .16, -.1), ("pink", .42, .1, -.04), ("purple", .18, .06, 0))):
        k.disc(mat, cx + dx, y - .45 - .08 * j, cz + dz, r, .2)
