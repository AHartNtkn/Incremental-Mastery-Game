"""Grade 4: corner_by_fitting_known_corners's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A shape is {"polygon": [[x, y], ...]} as drawn, its corners numbered
from 0 in that order; an angle drawn is {"rays": [[vertex, point], [vertex, point]]}, as draw_angle draws it; a
measure is a whole number of degrees.

The method lays corners of known measure (each one whose copies fit around a point, such as the corners of the
pattern pieces) on the corner: one that matches it exactly, or several side by side that fill it exactly. A drawn
shape's corners are only near their true size; the known corners the method uses are all whole multiples of 15
degrees, so the corner's measure is the multiple of 15 nearest the drawn corner.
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


def _measure(shape, corner):
    d = _drawn(shape, corner)
    m = 15 * round(d / 15)
    if not 0 < m < 360 or abs(d - m) > 5:
        raise ValueError("no corners of known measure fill this corner exactly")
    return m


def _angle(a):
    (v, p), (w, q) = a["rays"]
    if v != w:
        raise ValueError("the rays don't share their endpoint")
    (ax, ay), (bx, by), (cx, cy) = p, v, q
    t = abs(math.degrees(math.atan2(ay - by, ax - bx) - math.atan2(cy - by, cx - bx))) % 360
    return round(min(t, 360 - t))


def _known(p):
    return isinstance(p, int) and 0 < p < 360 and 360 % p == 0


def _match(result, shape, corner, angle=None):
    """The corner laid on one corner of known measure matches it, so it has that measure."""
    if angle is not None and _angle(angle) != result:
        return False
    return _known(result) and result == _measure(shape, corner)


def _fill(result, shape, corner):
    """Corners of known measure that, side by side, fill the corner exactly."""
    return (isinstance(result, list) and len(result) >= 2 and all(_known(p) for p in result)
            and sum(result) == _measure(shape, corner))


RULES = {
    "corner_by_fitting_known_corners": {
        "result": {
            "words": "the corner's measure in degrees: the measure of the known corner it matches exactly, or the "
                     "sum of the measures of the known corners that, side by side, fill it exactly",
            "run": _measure,
            "takes": lambda shape, corner: _measure(shape, corner) > 0,
        },
        "match": {
            "words": "the corner's measure, from a corner of known measure that the corner, laid on it, matches "
                     "exactly",
            "check": _match,
        },
        "fill": {
            "words": "the measures of corners of known measure (each a corner whose copies fit around a point) "
                     "that, placed side by side, fill the corner exactly, in any order",
            "check": _fill,
        },
    },
}
