"""Grade 4: corner_by_fitting's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A shape is {"polygon": [[x, y], ...]} as drawn, its corners numbered
from 0 in that order; an angle drawn is {"rays": [[vertex, point], [vertex, point]]}, as draw_angle draws it; a
measure is a whole number of degrees.

A drawn shape's corners are only near their true size, so a corner is measured the way the skill measures it: by how
many copies of it fit around a point (360 divided by the drawn corner, to the nearest whole number), the corner then
being a full turn shared equally among them.
"""
import math


def _drawn(shape, corner):
    """The drawn corner's size in degrees, inside the shape."""
    ps = shape["polygon"]
    n = len(ps)
    (ax, ay), (bx, by), (cx, cy) = ps[corner - 1], ps[corner], ps[(corner + 1) % n]
    turn = math.degrees(math.atan2(ay - by, ax - bx) - math.atan2(cy - by, cx - bx)) % 360
    area = sum(ps[i][0] * ps[(i + 1) % n][1] - ps[(i + 1) % n][0] * ps[i][1] for i in range(n))
    return turn if area > 0 else 360 - turn


def _copies(shape, corner):
    """How many copies of the corner fit around a point."""
    n = round(360 / _drawn(shape, corner))
    if n < 2:
        raise ValueError("copies of this corner don't fill the space around a point")
    return n


def _measure(shape, corner):
    n = _copies(shape, corner)
    if 360 % n:
        raise ValueError("not a whole number of degrees")
    return 360 // n


def _angle(a):
    (v, p), (w, q) = a["rays"]
    if v != w:
        raise ValueError("the rays don't share their endpoint")
    (ax, ay), (bx, by), (cx, cy) = p, v, q
    t = abs(math.degrees(math.atan2(ay - by, ax - bx) - math.atan2(cy - by, cx - bx))) % 360
    return round(min(t, 360 - t))


def _match(result, shape, corner, angle=None):
    """The corner laid on an angle of known size matches it, so it has that size."""
    return result == _measure(shape, corner) and (angle is None or _angle(angle) == result)


def _fill(result, shape, corner):
    """Corners of known size, each one that copies of fit around a point, that together fill the corner."""
    return (isinstance(result, list) and len(result) >= 2
            and all(isinstance(p, int) and 0 < p < 360 and 360 % p == 0 for p in result)
            and sum(result) == _measure(shape, corner))


RULES = {
    "corner_by_fitting": {
        "result": {
            "words": "the corner's measure in degrees: 360 shared equally among the copies of it that fit around a "
                     "point without gaps or overlaps",
            "run": _measure,
        },
        "count_copies": {
            "words": "how many copies of the corner fit around one point without gaps or overlaps",
            "run": _copies,
        },
        "copies_equal": {
            "words": "whether the copies of the corner, stacked, match exactly (they are copies of one corner, so "
                     "they always do: true)",
            "run": lambda shape, corner: True,
        },
        "match": {
            "words": "the corner's measure, from an angle of known measure that the corner, laid on it, matches "
                     "exactly",
            "check": _match,
        },
        "fill": {
            "words": "the measures of corners of known size (each a corner whose copies fit around a point) that, "
                     "placed side by side, fill the corner exactly, in any order",
            "check": _fill,
        },
    },
}
