"""Divide at one digit: the Unpacking Stairs, a crate depot that is a flight of stairs. Two big crates stay shut, one
for each of two; the one left over tips open and ten little ones pour out, down to the two waiting at the foot."""
import math

HIGH, EDGE, W, RISE = 5.6, -.2, .65, .5   # the tower's top, where the stairs start, and each tread


def little(k, x, y, z, s=.48):
    k.box("red", x, y, z, s, s, s)


def draw(k):
    # plain cardboard walls, waiting for paint
    k.box("card", -2.6, 0, 0, 4.8, 3.0, HIGH)
    k.box("lightwood", -2.6, -.08, HIGH, 4.8, 3.1, .3)
    for i in range(8):
        x, h = EDGE + W * (i + .5), HIGH - (i + 1) * RISE
        k.box("card", x, 0, 0, W, 1.2, h)
        k.box("lightwood", x, -.08, h - .25, W, 1.28, .25)
        little(k, x, .25, h + .02)
    # the first two of the ten, still in the air
    for i in (-2, -1):
        little(k, EDGE + W * (i + .5), .25, HIGH - (i + 1) * RISE + .02)
    # one big crate each, lid shut
    for x in (-4.38, -3.1):
        k.box("red", x, .3, HIGH + .3, 1.15, .7, 1.2)
        k.box("cream", x, .26, HIGH + 1.3, 1.2, .76, .22)
    # and the one left over, tipped on the edge, its mouth toward the stairs
    cx, cz, a = -1.6, HIGH + 1.55, -.62

    def bar(u0, v0, u1, v1, mat, y, d, t):
        p = lambda u, v: (cx + u * math.cos(a) - v * math.sin(a), cz + u * math.sin(a) + v * math.cos(a))
        k.leaning(mat, *p(u0, v0), *p(u1, v1), y, t, d)

    bar(-.75, 0, .75, 0, "darkwood", .55, .9, 1.5)
    for v in (-.75, .75):
        bar(-.95, v, .85, v, "red", .15, 1.3, .36)
    bar(-.8, -.9, -.8, .9, "red", .15, 1.3, .36)
    bar(.75, .8, 1.75, 1.15, "cream", .15, 1.3, .28)      # its lid, flung open
    # the two that were waiting at the foot
    for x in (3.55, 4.4):
        little(k, x, -.95, 0, .6)
    k.door(-2.6, 0, w=1.2, h=1.8, mat="red")
    k.windows((-4.15, -1.05), 0, .65, .8, 1.05)
    k.windows((-4.1, -1.1), 0, 3.6, .8, 1.05)
    k.window(1.2, 0, .9, .7, .8)
