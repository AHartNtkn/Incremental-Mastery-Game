"""Grade 4: perpendicular_pairs's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A point is [x, y], a side is the segment [[x, y], [x, y]] between two
corners, and a right angle is the pair of sides that meet at it, [side, side]. The figure is a drawing: its corners
are given as measured, to a tenth, so a corner counts as a right angle when it is square as drawn, within the
tolerance below.
"""
import math as _math

# How far from 90 degrees a drawn corner may be and still be the right angle it was drawn as. The collected
# drawings' right-angled corners measure between 86 and 92 degrees and their other corners at least 8 degrees from
# square, so 5 degrees tells them apart.
_TOLERANCE = 5


def _pt(p):
    if not (isinstance(p, list) and len(p) == 2 and all(isinstance(c, (int, float)) and not isinstance(c, bool)
                                                         for c in p)):
        raise ValueError(p)
    return p


def _corner(before, corner, after):
    a, b, c = _pt(before), _pt(corner), _pt(after)
    u = (a[0] - b[0], a[1] - b[1])
    v = (c[0] - b[0], c[1] - b[1])
    lu, lv = _math.hypot(*u), _math.hypot(*v)
    if not lu or not lv:
        raise ValueError("a side of no length")
    cos = max(-1.0, min(1.0, (u[0] * v[0] + u[1] * v[1]) / (lu * lv)))
    if abs(_math.degrees(_math.acos(cos)) - 90) <= _TOLERANCE:
        return [[b, a], [b, c]]
    return False


def _polygon(figure):
    ps = figure["polygon"] if isinstance(figure, dict) else figure
    if not isinstance(ps, list) or len(ps) < 3:
        raise ValueError(figure)
    return ps


def _result(figure):
    ps = _polygon(figure)
    out = [_corner(ps[i - 1], ps[i], ps[(i + 1) % len(ps)]) for i in range(len(ps))]
    return [r for r in out if r]


def _gather(corners):
    if not isinstance(corners, list):
        raise ValueError(corners)
    return [c for c in corners if c]


def _same_pair(p):
    return sorted(sorted(side) for side in p)


def _same_pairs(v):
    return sorted(_same_pair(p) for p in v) if isinstance(v, list) else v


RULES = {
    "perpendicular_pairs": {
        "result": {
            "words": "each right angle of the figure, as the pair of sides that meet at that corner, in any order; "
                     "none if no corner is a right angle",
            "run": _result,
            "same": _same_pairs,
        },
        "corner": {
            "words": "one corner, from it and the corners on either side of it: if the two sides that meet there "
                     "make a right angle, that pair of sides; otherwise false",
            "run": _corner,
            "same": lambda v: _same_pair(v) if isinstance(v, list) else v,
        },
        "gather": {
            "words": "from what each corner gave: the pairs of perpendicular sides found, leaving out the corners "
                     "that aren't right angles; none if no corner is one",
            "run": _gather,
            "same": _same_pairs,
        },
    },
}
