"""Grade 4: has_perpendicular's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A shape is a record of its sides, as the problems' givens write it:
"segments" and "lines", each a list of [[x, y], [x, y]]. The result is true or false.
"""
import math as _math


_TOL = 0.01  # a drawing's right angle: the cosine of the angle between the two directions at most this


def _dir(side):
    (x1, y1), (x2, y2) = side
    return x2 - x1, y2 - y1


def _perpendicular(a, b):
    (ax, ay), (bx, by) = _dir(a), _dir(b)
    na, nb = _math.hypot(ax, ay), _math.hypot(bx, by)
    if na == 0 or nb == 0:
        raise ValueError("a side of no length")
    return abs(ax * bx + ay * by) <= _TOL * na * nb


def _any(shape):
    sides = list(shape.get("segments") or []) + list(shape.get("lines") or [])
    if len(sides) < 2:
        raise ValueError("fewer than two sides")
    return any(_perpendicular(sides[i], sides[j]) for i in range(len(sides)) for j in range(i + 1, len(sides)))


RULES = {
    "has_perpendicular": {
        "result": {
            "words": "true if some two of the shape's sides (segments or lines) run at a right angle to each other, "
                     "so that the lines through them cross making right angles; false if no two do",
            "run": _any,
        },
    },
}
