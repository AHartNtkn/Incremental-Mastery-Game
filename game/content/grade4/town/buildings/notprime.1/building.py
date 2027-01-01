"""No divisor yet, try the next prime: a wooden marble-run house. Marble 49 has rolled past the gate of 2 and the gate of 3,
and no share came out even, so on it rolls to the gates of 5 and 7. Its upgrades build the second run and paint the house.

Everything on the run is placed by where it is seen: `v` is its height up the front of the picture, whatever its depth y."""
import math

import numpy as np

HALF, TOP = 3.4, 7.75                                  # the wall
UPPER = ((-2.95, 5.75), (3.9, 4.9))                    # each chute: its left and right ends, as (x, v)
LOWER = ((-3.4, 1.95), (3.9, 2.75))
FRONT = -1.5                                           # the depth of the chutes
PIPS = {2: [(-.35, .35), (.35, -.35)], 3: [(-.45, .45), (0, 0), (.45, -.45)],
        5: [(-.4, .45), (.4, .45), (0, 0), (-.4, -.45), (.4, -.45)],
        7: [(-.25, .48), (.25, .48), (-.5, 0), (0, 0), (.5, 0), (-.25, -.48), (.25, -.48)]}


def along(run, x):
    (a, va), (b, vb) = run
    return va + (vb - va) * (x - a) / (b - a)


def stroke(k, mat, points, thick, y=FRONT, **kw):
    """A band through points (x, v), its face turned to the camera and the sun so that it is one bright colour throughout."""
    for (x0, v0), (x1, v1) in zip(points, points[1:]):
        length = math.hypot(x1 - x0, v1 - v0)
        ex, ev = (x1 - x0) / length, (v1 - v0) / length
        x0, v0, x1, v1 = x0 - ex * .05, v0 - ev * .05, x1 + ex * .05, v1 + ev * .05
        mid, t = (v0 + v1) / 2, thick / 2
        face = mid - 2 * y                             # the face is the plane z - y = face
        side = -ev * x0 + ex * v0
        planes = [((ex, ev, ev), ex * x1 + ev * v1), ((-ex, -ev, -ev), -(ex * x0 + ev * v0)),
                  ((-ev, ex, ex), side + t), ((ev, -ex, -ex), t - side),
                  ((0, -.7071, .7071), face * .7071), ((0, .7071, -.7071), (.1 - face) * .7071)]
        lo, hi = min(v0, v1) - thick, max(v0, v1) + thick
        k.poly(mat, planes, (min(x0, x1) - thick * .55, y - .35, lo - y - 1), (max(x0, x1) + thick * .55, y + 1, hi - y + 1), no_shadow=True, **kw)


def chute(k, points):
    """One clean orange trough with a thin pale lip."""
    stroke(k, "orange", points, .5)
    stroke(k, "white", [(x, v + .34) for x, v in points], .24, y=FRONT)


def marble(k, x, v, r, mat, y=-.4):
    k.ball(mat, x, y, v - y, r)
    k.ball("white", x - r * .35, y - r * .85, v - y + r * .45, r * .22, no_shadow=True)


def gate(k, n, x, v):
    """A white disc with as many dots as its prime."""
    k.disc("white", x, -.2, v + .2, .88, .1, no_shadow=True)
    for px, pv in PIPS[n]:
        k.box("navy", x + px - .02, -.3, v + pv + .3 - .15, .24, .06, .3, no_shadow=True)


def draw(k):
    k.box("lightwood", 0, 0, 0, 2 * HALF, 1.4, TOP)
    k.box("wood", 0, -.08, TOP, 2 * HALF + .16, 1.5, .14)
    k.door(0, 0, h=1.7)
    # the hole in the wall the marbles roll out of
    k.disc("black", -2.85, -.06, 6.15 + .06, .42, .06, no_shadow=True)
    (x, top), (_, low) = UPPER[1], LOWER[1]
    mid, r = (top + low) / 2, (top - low) / 2
    bend = [(x + .82 * math.cos(a), mid + r * math.sin(a)) for a in (math.pi / 2 - i * math.pi / 12 for i in range(13))]
    chute(k, [(-2.95, 6.2), (-2.8, 5.88), (-2.45, 5.69), *bend, LOWER[0]])
    gate(k, 2, -1.45, along(UPPER, -1.45) + 1.05)
    gate(k, 3, .85, along(UPPER, .85) + 1.05)
    # marble 49: two and three would not share it out, so it rolls on toward five
    x = 3.3
    v = along(UPPER, x) + 1.25
    marble(k, x, v, 1.08, "red")
    k.box("white", x, -1.49, v + 1.49 - .72, 1.45, .02, 1.44, text="49", ink="navy", letter=2, no_shadow=True)
