"""Is it prime?: a test tube rack house. The number is tried in tubes 2, 3, 5 and 7, and what none of them splits is a gem."""
import math


def facet(k, mat, points, y, d):
    """A flat piece facing us, its corners (x, z) given anticlockwise."""
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for (ax, az), (bx, bz) in zip(points, points[1:] + points[:1]):
        L = math.hypot(bx - ax, bz - az)
        n = ((bz - az) / L, 0, (ax - bx) / L)
        planes.append((n, n[0] * ax + n[2] * az))
    xs, zs = [p[0] for p in points], [p[1] for p in points]
    k.poly(mat, planes, (min(xs), y, min(zs)), (max(xs), y + d, max(zs)))


def gem(k, x, z, y, s=1.12):
    """A cut stone, its point at (x, z): three facets above the girdle and three below."""
    at = lambda *ps: [(x + a * s, z + b * s) for a, b in ps]
    g, t = 1.45, 2.3   # the girdle's and the table's heights
    facet(k, "pinkchalk", at((-1.05, g), (-.35, g), (-.6, t)), y, .5)
    facet(k, "pink", at((-.6, t), (-.35, g), (.35, g), (.6, t)), y, .5)
    facet(k, "red", at((.35, g), (1.05, g), (.6, t)), y, .5)
    facet(k, "pink", at((0, 0), (-.35, g), (-1.05, g)), y, .5)
    facet(k, "red", at((0, 0), (.35, g), (-.35, g)), y, .5)
    facet(k, "apple", at((0, 0), (1.05, g), (.35, g)), y, .5)


def draw(k):
    # the rack's foot is the ground floor
    k.box("lightwood", 0, 0, 0, 8.85, 3.0, 2.4)
    k.box("cream", 0, -.1, 2.4, 9, 3.2, .18)
    k.box("lightwood", 0, -.02, 2.58, 8.85, 3.0, .14)
    # four tubes, one for each divisor, fuller and taller as the divisor grows
    for i, (n, top) in enumerate(zip("2357", (7.5, 8.25, 9.0, 9.75))):
        x = -3.6 + i * 1.62
        k.ball("teal", x, 1.3, 3.4, .68)
        k.cyl("teal", x, 1.3, 3.4, .68, top - 4.5)
        k.cyl("glass", x, 1.3, top - 1.1, .68, 1.1)
        k.cyl("white", x, 1.3, top, .82, .2)
        k.cyl("metal", x, 1.3, top + .2, .58, .03)
        k.box("white", x, .5, 5.1, 1, .14, 1.15, text=n, ink="black")
        for dx, dz, r in ((-.3, .25, .13), (.2, .55, .1)):
            k.ball("white", x + dx, .68, top - 1.45 - dz, r)
    # the rack's upper board and its two posts
    for x in (-4.3, 1.97):
        k.box("wood", x, .75, 2.72, .35, 1, 2.6)
    k.box("lightwood", -1.17, .45, 4.55, 6.65, 1.6, .4)
    # what nothing splits
    x, y = 3.3, .7
    k.cyl("white", x, y + .25, 2.72, .95, 1.0)
    k.cyl("brass", x, y + .25, 3.72, 1.05, .25)
    k.cyl("navy", x, y + .25, 3.97, .8, .1)
    gem(k, x, 4.05, y)
    # its glint and its sparkle
    facet(k, "white", [(x - .62, 5.95), (x - .42, 5.95), (x - .2, 6.45), (x - .4, 6.45)], y - .04, .05)
    sx, sz = 4.15, 7.2
    k.box("white", sx, y - .3, sz - .3, .12, .1, .75)
    k.box("white", sx, y - .3, sz, .7, .1, .14)
    k.door(-1.0, 0, mat="teal")
    k.windows((-3.05, 1.15, 3.05), 0, .65, 1.0, 1.1)
