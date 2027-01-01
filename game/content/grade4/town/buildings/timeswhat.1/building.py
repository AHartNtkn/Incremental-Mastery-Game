"""The two-slide tower, its first day: bare wood, a plank slide on stacks of 4, 3, 2 and 1 flowerpots, and another on 4, 2, 1 and half."""
import math

U = 1.4                               # one flowerpot's height
XS = (2.1, 3.2, 4.3, 5.4)               # the stacks, from the tower outward
TOP = 4 * U
LEFT, RIGHT = (4, 3, 2, 1), (4, 2, 1, .5)   # one less each time, and half each time


def straight():
    """Down the left stacks in one even line."""
    return [(-1.7, TOP), (-2.1, TOP), (-5.4, U), (-5.77, .93)]


def swoop():
    """Down the right stacks, halving from each to the next, and a flick up at the end."""
    pts = [(1.7, TOP), (2.1, TOP)]
    pts += [(2.1 + 1.1 * i / 8, TOP * 2 ** (-i / 8)) for i in range(1, 25)]
    return pts + [(5.6, .74), (5.72, .95), (5.82, 1.18)]


def bars(k, mat, pts, lift, y, thick, depth):
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        if x1 < x0:
            x0, z0, x1, z1 = x1, z1, x0, z0
        k.leaning(mat, x0, z0 + lift, x1, z1 + lift, y, thick, depth, no_shadow=True)


def pot(k, x, z, h):
    """A flowerpot seen from the front: a small foot, a belly and a wide bright rim."""
    r = min(.34, h * .4)
    k.cone("terracotta", x, .55, z, .23, .38, h - r, no_shadow=True)
    k.cyl("orange", x, .55, z + h - r, .48, r, no_shadow=True, colour="#d57c47")


def draw(k):
    for side, counts in ((-1, LEFT), (1, RIGHT)):
        for x, n in zip(XS, counts):
            for i in range(int(n)):
                pot(k, side * x, i * U, U)
            if n % 1:
                pot(k, side * x, 0, U * n)
    for pts in (straight(), swoop()):
        bars(k, "lightwood", pts, .45, 0, .34, 1.0)
        bars(k, "darkwood", pts, .34, -.06, .14, .08)
        bars(k, "wood", pts, .82, .97, .34, .2)
    k.box("lightwood", 0, 0, 0, 3.0, 1.8, TOP - .1)
    k.door(0, 0, 0, mat="door")
    k.box("wood", 0, -.3, TOP - .2, 3.4, 2.1, .4)            # the deck the slides leave from
    k.box("navy", 0, .5, TOP + .2, 2.2, .5, 1.6)             # the way out
    for x in (-1.3, 1.3):
        k.box("wood", x, -.1, TOP + .2, .3, .3, 1.85)
    k.box("wood", 0, -.1, TOP + 1.85, 2.9, .9, .2)
