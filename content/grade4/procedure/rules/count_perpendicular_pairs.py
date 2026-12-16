"""Grade 4: count_perpendicular_pairs's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A shape is {"polygon": [[x, y], ...]} as drawn; a side is
[[x, y], [x, y]]; a pair of perpendicular sides is [side, side].

The shape is drawn, so its coordinates are near their true places: two sides are taken as perpendicular when the
angle between them is within one degree of a right angle.
"""
import math


def _perpendicular(s, t):
    (a, b), (c, d) = s
    (e, f), (g, h) = t
    u, v = (c - a, d - b), (g - e, h - f)
    cos = (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
    return abs(cos) < math.sin(math.radians(1))


def _count_pairs(shape):
    ps = shape["polygon"]
    n = len(ps)
    return sum(1 for i in range(n) if _perpendicular([ps[i - 1], ps[i]], [ps[i], ps[(i + 1) % n]]))


def _count(pairs):
    seen = {tuple(sorted(tuple(map(tuple, s)) for s in p)) for p in pairs}
    if len(seen) != len(pairs):
        raise ValueError("a pair listed twice")
    return len(pairs)


RULES = {
    "count_perpendicular_pairs": {
        "result": {
            "words": "how many pairs of sides meet at a right angle: one pair at each corner whose two sides are "
                     "perpendicular, inside or outside the shape",
            "run": _count_pairs,
        },
        "count": {
            "words": "how many pairs are in the list of the shape's pairs of perpendicular sides",
            "run": _count,
        },
    },
}
