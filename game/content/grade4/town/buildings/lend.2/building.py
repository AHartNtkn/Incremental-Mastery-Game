"""Open a whole into parts: a house that is a chocolate bar standing in its torn wrapper. One of its six squares has been
snapped into four little ones."""
import math


def piece(k, x, z, w, h, y=.3, d=1.4, bevel=.24, lean=0.0, mat="cocoa", **kw):
    """One bevelled square of chocolate standing about its middle (x, z), its face at y, tipped by `lean` (+ is clockwise)."""
    c, s = math.cos(lean), math.sin(lean)
    u, v = (c, 0, -s), (s, 0, c)                     # the square's own across and up
    mid = lambda n: n[0] * x + n[2] * z
    r = 1 / math.sqrt(2)
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for n, half in ((u, w / 2), ((-u[0], 0, -u[2]), w / 2), (v, h / 2), ((-v[0], 0, -v[2]), h / 2)):
        planes.append((n, mid(n) + half))
        planes.append(((n[0] * r, -r, n[2] * r), (mid(n) + half - y - bevel) * r))
    reach = (w + h) / 2 * .8
    k.poly(mat, planes, (x - reach, y, z - reach), (x + reach, y + d, z + reach), **kw)


LIT = dict(colour="#94604a")


def draw(k):
    # the bar: three squares across, two high; the top right one is gone from the slab, which holds the other five
    dark = dict(colour="#5e3b32")
    k.box("cocoa", 0, .6, 3.4, 4.76, .35, 1.75, **dark)
    k.box("cocoa", -.79, .6, 5.15, 3.18, .35, 1.75, **dark)
    for x, z in ((-1.59, 4.32), (0, 4.32), (1.59, 4.32), (-1.59, 6.02), (0, 6.02)):
        piece(k, x, z, 1.44, 1.54, y=.2, d=.6, bevel=.3, **LIT)
    # ...and there it is, snapped into four
    for x, z, lean in ((1.24, 5.79, -.03), (2.24, 5.82, .07), (1.22, 6.93, -.09), (2.31, 6.98, .16)):
        piece(k, x, z, .8, .84, y=.2, d=.3, bevel=.2, lean=lean, **LIT)

    # the wrapper round the foot of the bar
    k.box("blue", 0, 0, 0, 5.2, 2.4, 3.45)
    k.box("yellow", 0, -.04, 2.05, 5.24, .08, 1.15)
    k.box("cream", 0, -.08, 2.25, 4.3, .06, .75)
    piece(k, 0, 2.62, .56, .56, y=-.2, d=.12, bevel=.14, **LIT)          # the maker's mark: one little square
    k.door(0, -.02, w=1.2, h=1.8, mat="red")
    k.windows((-1.65, 1.65), 0, .65, .95, 1.0)
    # its mouth: silver foil torn into teeth
    foil = dict(colour="#c8c1c8")
    k.box("metal", 0, -.06, 3.32, 5.26, .5, .2, **foil)
    n = 9
    for i in range(n):
        x = -2.6 + (i + .5) * 5.2 / n
        k.gable("metal", x, -.06, 3.5, 5.2 / n, .2, (.42, .62, .3)[i % 3], **foil)
    # and its two top corners peeled back, silver side out
    for side in (-1, 1):
        k.leaning("blue", side * 2.4, 3.25, side * 2.95, 4.35, .0, .5, .5)
        k.leaning("metal", side * 2.27, 3.55, side * 2.75, 4.5, -.06, .26, .3)
        k.leaning("blue", side * 2.86, 4.35, side * 3.1, 3.72, -.02, .3, .4)
