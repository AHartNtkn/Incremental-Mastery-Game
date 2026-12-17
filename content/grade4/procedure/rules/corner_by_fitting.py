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


RULES = {
    "corner_by_fitting": {
        "result": {
            "words": "the corner's measure in degrees: 360 shared equally among the copies of it that fit around a "
                     "point without gaps or overlaps",
            "run": _measure,
            "takes": lambda shape, corner: _measure(shape, corner) > 0,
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
    },
}
