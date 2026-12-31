"""Multiply inside an expression: a little sweet shop under a forked lollipop. One stick splits in two, each arm in
three, six lollies (2 x 3). Its upgrades grow the shop and the candy tree; the count is always 1, 2, 6."""
import math

H = 2.5                              # the top of the shop's wall
HUB_X, HUB_Z, Y = 2.1, 5.1, .5      # where each arm forks again, and how far back the tree stands
HEADS = (-1.25, .75), (1.25, .75), (0, 1.95)


def disc(k, mat, x, y, z, r, d, **kw):
    """A flat round face that looks round from the town's camera: stretched upward to make up for the slant."""
    s = 1 / .7071
    planes = []
    for i in range(24):
        a = math.tau * i / 24
        n = (math.cos(a), 0, math.sin(a) / s)
        planes.append((n, n[0] * x + n[2] * z + r))
    k.poly(mat, planes + [((0, -1, 0), -y), ((0, 1, 0), y + d)], (x - r, y, z - r * s), (x + r, y + d, z + r * s), **kw)


def branch(k, s, arm, twig, knob):
    """One arm of the tree (s is -1 for the left, 1 for the right) and its three twigs."""
    c = HUB_X * s
    front = Y - arm / 4
    k.leaning("chalk", .22 * s, 4.3, c, HUB_Z, front, arm, .3)
    for dx, dz in HEADS:
        k.leaning("chalk", c, HUB_Z, c + dx, HUB_Z + dz, front + .02, twig, .3)
    k.ball("white", c, Y - .1, HUB_Z, knob)


def draw(k):
    k.box("cream", 0, 0, 0, 4.0, 2.8, H)
    k.box("white", 0, -.1, H, 4.2, 3.0, .25)
    k.box("teal", 0, .12, H + .25, 3.9, 2.6, .06)
    k.door(0, 0, 0, h=1.65)
    for x in (-1.35, 1.35):
        k.window(x, 0, .55, .55, .75)
    # the little tree
    k.cyl("red", 0, Y + .15, H + .31, .45, .25)
    k.leaning("chalk", 0, H + .4, 0, 4.35, Y, .5, .3)
    for s in (-1, 1):
        branch(k, s, .36, .26, .24)
        for dx, dz in HEADS:
            disc(k, "red", HUB_X * s + dx, Y - .14, HUB_Z + dz, .4, .2)
            disc(k, "pink", HUB_X * s + dx - .08, Y - .18, HUB_Z + dz + .1, .15, .05, no_shadow=True)
