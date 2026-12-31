"""Perimeter of a rectangle: a long plank house whose roof garden a great snail walks the whole way round, long side,
short side, long side, short side, leaving a silver trail that closes. The snail is alive, so the game draws it
(life/acts/great-snail@perimeter.1.ts). Its upgrades make it a little flowerpot castle."""
import math

H = 2.6            # the top of the walk round the roof
W, D = 4.55, 5.8   # half the width, and the depth
CORNER = 5.14      # where a pot, and later a tower, stands at each side
FRONT, BACK = .15, D - .2
TRAIL = 4.06, .8, D - .65   # its half width, and its near and far sides


def draw(k):
    k.box("lightwood", 0, 0, 0, 2 * W, D, H - .1)
    k.box("cocoa", 0, -.1, H - .1, 2 * W, D + .1, .1)
    k.box("lightleaf", 0, 1.1, H, 7.2, D - 2.4, .08)
    trail(k)
    for x in (-CORNER, CORNER):
        for y in (FRONT, BACK):
            pot(k, x, y)
    for x in (-3.65, -2.1, 2.1, 3.65):
        k.window(x, 0, .9, .8, 1.0)
    k.door(0, 0, w=1.4, h=1.85, mat="green")
    k.disc("pink", 0, -.24, 1.25, .34, .1)    # a snail shell for a knocker
    k.disc("purple", .04, -.28, 1.23, .17, .1)


def pot(k, x, y):
    """A little bush in a flowerpot, where a tower may one day grow."""
    k.cyl("terracotta", x, y, 0, .4, H - .2)
    k.cyl("cream", x, y, H - .55, .47, .18)
    k.cyl("terracotta", x, y, H - .2, .5, .35)
    k.ball("leaf", x, y, H + .45, .42)
    k.ball("lightleaf", x - .12, y - .14, H + .62, .22)


def tower(k, x, y, top, cone):
    """A tall flowerpot with a clipped cone of leaves for its roof."""
    k.cone("terracotta", x, y, 0, .52, .6, top)
    k.cyl("cream", x, y, H - .55, .67, .18)
    k.cyl("terracotta", x, y, top, .72, .42)
    k.cone("leaf", x, y, top + .42, .68, 0, cone)


def trail(k, z=H):
    """A thin silver line that sways a little, as a snail does, with a glint now and then. It has no end."""
    x, near, far = TRAIL
    corners = ((-x, near), (x, near), (x, far), (-x, far), (-x, near))
    gone = 0.0
    for (x0, y0), (x1, y1) in zip(corners, corners[1:]):
        length = abs(x1 - x0) + abs(y1 - y0)
        n = int(length / .06)
        for i in range(n + 1):
            t = i / n
            w = .06 * math.sin(t * math.pi * max(2, round(length / 1.6)))
            a, b = x0 + (x1 - x0) * t + (w if x0 == x1 else 0), y0 + (y1 - y0) * t + (w if y0 == y1 else 0)
            glint = (gone + t * length) % 4.5 < .35
            k.box("white", a, b - .08, z, .14, .16, .03, colour="#b0d3db" if glint else "#e6e3e3", no_shadow=True)
        gone += length
