"""Grade 4: parallel_pairs's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

The figure is given as the problems give it: {"polygon": its corners in order, "points": {name: [x, y]}}. A side is
named by its two corners' names written together ("AB", in either order); a pair of parallel sides is a list of the
two sides' names, and the figure's pairs are a list of such pairs, each once, in any order. How far a side goes is
[across, up]: its second corner's x less its first corner's, and likewise y.

A drawn figure's corners are where they were drawn, and drawn figures are off by a few degrees (sides meant to be
parallel in the collected figures differ by up to 2.6 degrees). Two sides of a drawn figure count as parallel when
their directions differ by less than 5 degrees.
"""
import math as _math

_DRAWN = 5  # degrees: see above


def _corners(figure, side):
    """The two corners of a side named by their names written together, in the order named."""
    pts = figure["points"]
    for i in range(1, len(side)):
        a, b = side[:i], side[i:]
        if a in pts and b in pts and a != b:
            return pts[a], pts[b]
    raise ValueError(f"{side} is not named by two of the figure's points")


def _is_side(figure, side):
    p, q = _corners(figure, side)
    poly = [list(c) for c in figure["polygon"]]
    n = len(poly)
    return any({tuple(poly[i]), tuple(poly[(i + 1) % n])} == {tuple(p), tuple(q)} for i in range(n))


def _go(p, q):
    v = [q[0] - p[0], q[1] - p[1]]
    return [int(c) if float(c).is_integer() else round(c, 6) for c in v]


def _angle(u, w):
    s = abs(u[0] * w[1] - u[1] * w[0]) / (_math.hypot(*u) * _math.hypot(*w))
    return _math.degrees(_math.asin(min(1.0, s)))


def _sides(figure):
    names = {tuple(v): k for k, v in figure["points"].items()}
    poly = figure["polygon"]
    n = len(poly)
    return [(names[tuple(poly[i])] + names[tuple(poly[(i + 1) % n])], poly[i], poly[(i + 1) % n]) for i in range(n)]


def _result(figure):
    s = _sides(figure)
    return [[a[0], b[0]] for i, a in enumerate(s) for b in s[i + 1:]
            if _angle(_go(a[1], a[2]), _go(b[1], b[2])) < _DRAWN]


def _pair_check(result, figure):
    if not (isinstance(result, list) and len(result) == 2 and all(isinstance(x, str) for x in result)):
        return False
    a, b = result
    if not (_is_side(figure, a) and _is_side(figure, b)) or set(a) == set(b):
        return False
    return _angle(_go(*_corners(figure, a)), _go(*_corners(figure, b))) < _DRAWN


def _shift(figure, sides):
    return [_go(*_corners(figure, s)) for s in sides]


def _compare(sides, shifts):
    (a, b), (u, w) = sides, shifts
    return [a, b] if u[0] * w[1] - u[1] * w[0] == 0 else []


def _side_key(s):
    return "".join(sorted(s))


def _same(v):
    """Pairs compared as sets of sides, each side by its corners in either order; one pair alone is a list of one."""
    if isinstance(v, list) and len(v) == 2 and all(isinstance(x, str) for x in v):
        v = [v]
    return sorted(sorted(_side_key(s) for s in p) for p in v if p)


RULES = {
    "parallel_pairs": {
        "result": {
            "words": "every pair of the figure's sides that are parallel, each pair once, or none: two sides are "
                     "parallel when they run the same way (in a drawn figure, within the few degrees a drawing is "
                     "off by)",
            "run": _result,
            "same": _same,
        },
        "shift": {
            "words": "how far each of the named sides goes, from its first-named corner to its second: [how many "
                     "across, how many up] (down and to the left counting less than 0)",
            "run": _shift,
        },
        "compare": {
            "words": "two sides and how far each goes: the two sides as a parallel pair if one's across and up are "
                     "the same multiple of the other's, else no pair (an empty list)",
            "run": _compare,
            "same": _same,
        },
        "pair": {
            "words": "a pair of the figure's sides that are parallel: two of its sides that run the same way (in a "
                     "drawn figure, within the few degrees a drawing is off by)",
            "check": _pair_check,
        },
    },
}
