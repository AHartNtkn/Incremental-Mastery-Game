"""The garden carousel on its first day: a ladybird, a bee and a frog go round under plain canvas, on a small bare house."""
import math

import numpy as np

CY, A, B = 2.0, 5.05, 2.0            # the middle of the round, and its half width and half depth
EAVE, APEX = 6.9, 9.45
HEM = .48                            # how high the roof's hem is
EA, EB = A + .1, B + .08             # the roof reaches a little past the deck
DECK = 3.0                           # the floor the riders go round on
PLACE = (-3.9, -1.95, 0.0, 1.95, 3.9)   # the five riders, left to right: frog, ladybird, bee, frog, ladybird
S = 1.34                             # a rider's size


def rider_y(x):
    return CY - 1.65 * math.sqrt(1 - (x / 4.8) ** 2)


def ring(a, b, n=16):
    ts = [-math.pi / 2 + (i - .5) * 2 * math.pi / n for i in range(n + 1)]
    return [(a * math.cos(t), CY + b * math.sin(t)) for t in ts]


def prism(k, mat, a, b, z, h, n=20):
    pts = ring(a, b, n)
    planes = [((0, 0, -1), -z), ((0, 0, 1), z + h)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        nx, ny = y1 - y0, x0 - x1
        l = math.hypot(nx, ny)
        planes.append(((nx / l, ny / l, 0), (nx * x0 + ny * y0) / l))
    k.poly(mat, planes, (-a * 1.03, CY - b * 1.03, z), (a * 1.03, CY + b * 1.03, z + h))


def wedge(k, mat, i, lift=0.0, top=None, low=None):
    """The roof's i-th slice, from the eave to the peak, or only as high as `top`."""
    (x0, y0), (x1, y1) = ring(EA, EB)[i:i + 2]
    p, q = np.array((x0, y0, EAVE + lift)), np.array((x1, y1, EAVE + lift))
    peak, axis = np.array((0, CY, APEX + lift)), np.array((0, CY, EAVE + lift))
    inside = (p + q + peak + axis) / 4
    planes = [((0, 0, -1), -(EAVE + lift))]
    if low is not None:
        planes.append(((0, 0, -1), -low))
    if top is not None:
        planes.append(((0, 0, 1), top))
    for tri in ((p, q, peak), (p, peak, axis), (q, peak, axis)):
        m = np.cross(tri[1] - tri[0], tri[2] - tri[0])
        m = m / np.linalg.norm(m)
        d = float(m @ tri[0])
        if m @ inside > d:
            m, d = -m, -d
        planes.append((tuple(m), d))
    lo = np.minimum(np.minimum(p, q), axis)
    hi = np.maximum(np.maximum(p, q), peak)
    k.poly(mat, planes, tuple(lo), tuple(hi))


class Big:
    """The same shapes, a rider's size larger about its foot."""
    def __init__(self, k, x, y, z):
        self.k, self.o = k, (x, y, z)

    def at_(self, x, y, z):
        return tuple(o + (v - o) * S for v, o in zip((x, y, z), self.o))

    def ball(self, m, x, y, z, r, tall=1):
        self.k.ball(m, *self.at_(x, y, z), r * S, tall)

    def box(self, m, x, y, z, w, d, h):
        self.k.box(m, *self.at_(x, y, z), w * S, d * S, h * S)

    def cyl(self, m, x, y, z, r, h):
        self.k.cyl(m, *self.at_(x, y, z), r * S, h * S)

    def disc(self, m, x, y, z, r, length):
        self.k.disc(m, *self.at_(x, y, z), r * S, length * S)


def on_ball(k, mat, c, r, a, b, size):
    """A dot on the round body about c, seen `a` to the right of its middle and `b` above it: we look down at 45 degrees,
    so it goes where the line of sight meets the ball."""
    back = (-b + math.sqrt(max(0, 2 * r * r - 2 * a * a - b * b))) / 2
    k.ball(mat, c[0] + a * 1.02, c[1] - back * 1.02, c[2] + (back + b) * 1.02, size)


def ladybird(k, x, y, z):
    body = (x, y - .12, z + .52)
    k.ball("red", *body, .66)
    k.ball("black", x, y - .3, z + 1.18, .28)
    for s in (-1, 1):
        k.ball("black", x + s * .27, y - .3, z + 1.5, .09)
        on_ball(k, "white", (x, y - .3, z + 1.18), .28, s * .12, .02, .08)
        for a, b in ((.36, .12), (.27, -.34)):
            on_ball(k, "black", body, .66, s * a, b, .15)
    for i in range(12):
        on_ball(k, "black", body, .66, 0, .3 - .08 * i, .06)


def bee(k, x, y, z):
    body = (x, y - .12, z + .64)
    for s in (-1, 1):
        k.ball("bluechalk", x + s * .5, y + .15, z + 1.22, .29, 1.1)
    k.ball("yellow", *body, .64)
    for s in (-1, 1):
        on_ball(k, "black", body, .64, s * .22, .22, .11)
    for band in (-.12, -.42):
        for i in range(21):
            a = -.56 + .056 * i
            if 2 * a * a + 2 * band * band < 1.6 * .64 ** 2 + a * a:
                on_ball(k, "black", body, .64, a, band - .1 * (a / .6) ** 2, .085)


def frog(k, x, y, z):
    k.ball("lightleaf", x, y - .1, z + .52, .63, .85)
    for s in (-1, 1):
        k.ball("lightleaf", x + s * .33, y - .1, z + 1.03, .31)
        k.disc("white", x + s * .33, y - .48, z + 1.08, .22, .1)
        k.disc("black", x + s * .33, y - .54, z + 1.06, .11, .1)
    k.box("black", x, y - .78, z + .55, .62, .1, .09)
    k.ball("cream", x, y - .44, z + .22, .34, .7)


def rider(k, place, kind):
    """One rider on its pole, at one of the five places."""
    x = PLACE[place]
    y = rider_y(x)
    k.cyl("brass", x, y + .1, DECK, .1, EAVE - DECK)
    kind(Big(k, x, y, DECK + .55), x, y, DECK + .55)


def draw(k):
    # the little house under the ride
    k.box("card", 0, .55, 0, 5.8, 2.6, 2.7)
    k.box("cream", 0, .51, 0, 5.8, .08, .14)
    k.door(0, .55, mat="purple")
    for x in (-1.95, 1.95):
        k.window(x, .55, .8, .8, .9)
    # the floor the riders go round on, and the middle of the ride
    prism(k, "cream", A, B, 2.6, .22)
    prism(k, "lightwood", A - .08, B - .06, 2.82, .18)
    prism(k, "navy", 3.2, 1.0, DECK, 3.7)
    for place, kind in ((1, ladybird), (2, bee), (3, frog)):
        rider(k, place, kind)
    # a plain canvas roof with a brass knob
    for i in range(16):
        wedge(k, "tape" if i % 2 else "cream", i)
    k.cyl("brass", 0, CY, APEX - .3, .3, .5)
    k.ball("yellow", 0, CY, APEX + .45, .36)
