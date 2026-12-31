"""Multiply by a number ending in 0: the flower-number shop. 46 stands on the roof and a great nought rolls down its ramp
from the loft to join the end: 460. The upgrades paint the shop and set it all in bloom."""
import math

LOFT, WALL = 3.85, 2.8          # the loft tower's middle; the shop's eaves
SILL, TOP = 4.6, 7.0            # where the noughts come out; the loft's top
X0, X1 = .4, 2.75               # the ramp, from the roof up to the loft
LO, MID, HI = 3.55, 4.85, 6.6

FOUR = [(-2.95, LO), (-2.95, HI), (-4.5, MID - .1), (-2.55, MID - .1)]
SIX = [(-.3, HI), (-1.3, HI), (-1.8, HI - .55), (-1.8, LO + .3), (-1.5, LO), (-.45, LO), (-.15, LO + .3), (-.15, MID), (-.45, MID + .3), (-1.8, MID + .3)]


def nought():
    tilt, cx, cz = .24, 1.5, 5.92
    ring = []
    for i in range(33):
        a = i / 32 * 2 * math.pi
        x, z = .85 * math.cos(a), 1.5 * math.sin(a)
        ring.append((cx + x * math.cos(tilt) - z * math.sin(tilt), cz + x * math.sin(tilt) + z * math.cos(tilt)))
    return ring


def stroke(k, mat, points, eye=None, every=.9, y=-.05, size=.16):
    """Balls packed along a line; `eye` dots a few along it."""
    for (x0, z0), (x1, z1) in zip(points, points[1:]):
        n = max(1, round(math.hypot(x1 - x0, z1 - z0) / .2))
        for i in range(n + 1):
            k.ball(mat, x0 + (x1 - x0) * i / n, y, z0 + (z1 - z0) * i / n, .34)
    if eye:
        run = every / 2
        for (x0, z0), (x1, z1) in zip(points, points[1:]):
            L = math.hypot(x1 - x0, z1 - z0)
            while run < L:
                k.ball(eye, x0 + (x1 - x0) * run / L, y - .24, z0 + (z1 - z0) * run / L + .06, size)
                run += every
            run -= L


def ramp(k, mat, rail, y=-.3):
    slope = math.atan2(SILL - WALL - .4, X1 - X0)
    nx, nz = -math.sin(slope), math.cos(slope)
    z0 = WALL + .4
    k.poly(mat, [((nx, 0, nz), nx * X0 + nz * z0), ((0, -1, 0), -y), ((0, 1, 0), 1.3), ((0, 0, -1), -z0), ((1, 0, 0), X1)],
           (X0, y, z0), (X1, 1.3, SILL))
    k.leaning(rail, X0 + .25, z0 + .03, X1 - .15, SILL - .25, y - .04, .3, .05)


def draw(k):
    # the shop, still bare boards
    k.box("lightwood", -1.025, 0, 0, 7.55, 3.0, WALL)
    k.box("terracotta", -1.125, -.25, WALL, 7.75, 3.4, .4)
    k.door(-1.1)
    for x in (-3.4, 1.2):
        k.window(x, 0, .85, 1.2, 1.1)
    # the loft the noughts come from
    k.box("lightwood", LOFT, 0, 0, 2.2, 2.4, TOP)
    k.box("black", LOFT, -.03, SILL, 1.7, .1, 1.4)
    k.disc("black", LOFT, -.03, SILL + 1.4, .85, .1)
    k.window(LOFT, 0, 1.0, 1.0, 1.15)

    ramp(k, "wood", "darkwood")
    # the number: wicker frames waiting for their flowers
    for shape in (FOUR, SIX, nought()):
        stroke(k, "leaf", shape, "lightleaf", .55)
