"""Divide by 10, 100 or 1000: a ribbon shop whose great scissors have just snipped the ribbon 4725 two figures from the end,
so that 47 comes away and 25 is left over. Its upgrades paint it, roof it and fill its two bare reels with ribbon."""
import math


def handles(k, mat, y):
    """The stems and finger rings of the great scissors, whose pivot is 6.7 up."""
    for side in (-1, 1):
        k.leaning(mat, side * .1, 6.7, side * .85, 8.6, y, .75, .4, no_shadow=True)
        pts = [(side * 1.0 + .65 * math.cos(2 * math.pi * i / 14), 9.45 + 1.15 * math.sin(2 * math.pi * i / 14)) for i in range(14)]
        for i in range(14):
            (a, b), (c, d) = pts[i], pts[(i + 1) % 14]
            k.leaning(mat, a, b, c, d, y, .6, .4, no_shadow=True)
            k.disc(mat, c, y, d, .3, .4, no_shadow=True)


def blade(k, x0, z0, x1, z1, wide, y):
    """Broad at (x0, z0), pointed at (x1, z1)."""
    L = math.hypot(x1 - x0, z1 - z0)
    ux, uz = (x1 - x0) / L, (z1 - z0) / L
    nx, nz = -uz, ux
    planes = [((-ux, 0, -uz), -(ux * x0 + uz * z0)), ((0, -1, 0), -y), ((0, 1, 0), y + .3)]
    for s in (-1, 1):
        px, pz = x0 + s * nx * wide / 2, z0 + s * nz * wide / 2
        ex, ez = x1 - px, z1 - pz
        m = math.hypot(ex, ez)
        ox, oz = -ez / m, ex / m
        if ox * s * nx + oz * s * nz < 0:
            ox, oz = -ox, -oz
        planes.append(((ox, 0, oz), ox * x1 + oz * z1))
    k.poly("metal", planes, (min(x0, x1) - wide, y, min(z0, z1) - wide), (max(x0, x1) + wide, y + .3, max(z0, z1) + wide), no_shadow=True, colour="#b0d3db")


def half(k, side, text):
    """Half the ribbon, from its reel to the cut, where the end is notched."""
    y, z0, z1, inner, outer, tip = -.9, 3.0, 5.6, .95, 4.2, .45
    mid = (z0 + z1) / 2
    k.box("cream", side * (inner + outer) / 2, y, z0, outer - inner, .2, z1 - z0, text=text, ink="black", letter=3)
    for edge, up in ((z1, 1), (z0, -1)):
        slope = (mid - edge) / (inner - tip)     # along |x|, from the point at the edge to the bottom of the notch
        l = math.hypot(slope, 1)
        n = (up * side * slope / l, 0, -up / l)
        planes = [(n, -up * (edge - slope * tip) / l), ((0, -1, 0), -y), ((0, 1, 0), y + .2), ((-side, 0, 0), -tip), ((side, 0, 0), inner),
                  ((0, 0, up), up * edge), ((0, 0, -up), -up * mid)]
        xs = sorted((side * tip, side * inner))
        k.poly("cream", planes, (xs[0], y, min(mid, edge)), (xs[1], y + .2, max(mid, edge)))


def draw(k):
    # the shop, still bare card
    k.box("card", 0, 0, 0, 8.0, 3.4, 5.9)
    k.box("cream", 0, -.15, 5.9, 8.3, 3.7, .3)
    k.box("lightwood", 0, .05, 6.2, 7.9, 3.3, .1)
    k.door(0, 0, w=1.3, h=1.85)
    k.windows((-2.5, 2.5), 0, .65, 1.7, 1.3)
    # an empty reel at each end of the ribbon
    for x in (-5.0, 5.0):
        k.cyl("lightwood", x, 0, 0, 1.0, .45)
        k.cyl("lightwood", x, 0, .45, .35, 5.2)
        k.cyl("lightwood", x, 0, 5.65, 1.0, .4)
    half(k, -1, "47")
    half(k, 1, "25")
    # the scissors, their points in the cut
    y = -1.45
    for side in (-1, 1):
        blade(k, side * .12, 6.7, side * 1.0, 3.45, .9, y - .06 * (side + 1))
    handles(k, "black", y - .2)
    k.disc("brass", 0, y - .45, 6.7, .42, .2)
