"""Open a whole into parts: a house that is a chocolate bar in its blue wrapper. One of its six squares has been opened
into four little ones: three still sit in its place, and the fourth is set in the door. Its upgrades make it a warm cocoa
bath house."""
import math

LIT = dict(colour="#94604a")
DARK = dict(colour="#5e3b32")
FOIL = dict(colour="#c8c1c8")
Q = .8            # the side of a quarter of a square


def piece(k, x, z, w, h, y=.3, d=1.4, bevel=.24, lean=0.0, mat="cocoa", **kw):
    """One bevelled square of chocolate standing about its middle (x, z), its face at y."""
    c, s = math.cos(lean), math.sin(lean)
    u, v = (c, 0, -s), (s, 0, c)
    mid = lambda n: n[0] * x + n[2] * z
    r = 1 / math.sqrt(2)
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for n, half in ((u, w / 2), ((-u[0], 0, -u[2]), w / 2), (v, h / 2), ((-v[0], 0, -v[2]), h / 2)):
        planes.append((n, mid(n) + half))
        planes.append(((n[0] * r, -r, n[2] * r), (mid(n) + half - y - bevel) * r))
    reach = (w + h) / 2 * .8
    k.poly(mat, planes, (x - reach, y, z - reach), (x + reach, y + d, z + reach), **kw)


def draw(k):
    # the bar: five whole squares, and the place of the sixth
    k.box("cocoa", 0, .9, 3.4, 4.76, .35, 1.75, **DARK)
    k.box("cocoa", -.79, .9, 5.15, 3.18, .35, 1.75, **DARK)
    for x, z in ((-1.59, 4.32), (0, 4.32), (1.59, 4.32), (-1.59, 6.02), (0, 6.02)):
        piece(k, x, z, 1.44, 1.54, y=.5, d=.6, bevel=.3, **LIT)
    for x, z, lean in ((1.24, 5.66, -.03), (2.26, 5.7, .09), (2.31, 6.86, .17)):   # three quarters of the sixth
        piece(k, x, z, Q, Q + .04, y=.5, d=.3, bevel=.2, lean=lean, **LIT)

    # the wrapper round its foot
    k.box("blue", 0, 0, 0, 5.2, 2.4, 3.45)
    k.door(0, -.02, w=1.2, h=1.8, mat="red")
    piece(k, 0, 1.22, Q, Q, y=-.3, d=.14, bevel=.18, **LIT)              # the fourth quarter, set in the door
    k.windows((-1.65, 1.65), 0, .65, .95, 1.0)
    k.box("metal", 0, -.06, 3.32, 5.0, .5, .2, **FOIL)                   # the wrapper's mouth, torn into foil teeth
    for i in range(9):
        x = -2.5 + (i + .5) * 5 / 9
        k.gable("metal", x, -.06, 3.5, 5 / 9, .2, (.42, .62, .3)[i % 3], **FOIL)
