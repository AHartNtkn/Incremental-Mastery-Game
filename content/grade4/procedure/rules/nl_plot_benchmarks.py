"""Grade 4: nl_plot_benchmarks's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number is a whole number, a fraction "7/12" or a mixed number
"1 3/8". A point marked on the line is named by the number at it, so the fractions marked are written as the list of
their points, in any order and any form equal to them.
"""
import math
import re
from fractions import Fraction as _F


def _num(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    s = str(v).strip()
    m = re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", s)
    if m:
        return int(m[1]) + _F(int(m[2]), int(m[3]))
    return _F(s)


def _points(w, xs):
    """The fractions' points, each of which must lie between the whole w and the next whole."""
    if any(not w <= _num(x) <= w + 1 for x in xs):
        raise ValueError((w, xs))
    return list(xs)


def _place(x, parts, **ends):
    """The point at x on a stretch of the line from `from` to `to` cut into `parts` equal parts: x must fall on one
    of the cuts."""
    a, b, q = _num(ends["from"]), _num(ends["to"]), _num(x)
    k = (q - a) / ((b - a) / parts)
    if k.denominator != 1 or not 0 <= k <= parts:
        raise ValueError((x, ends, parts))
    return x


def _same_set(v):
    return sorted(str(_num(x)) for x in (v if isinstance(v, list) else [v]))


RULES = {
    "nl_plot_benchmarks": {
        "result": {
            "words": "each fraction's point on the line between the wholes, on its side of the half-way mark: the "
                     "points, named by their numbers, in any order",
            "run": _points,
            "same": _same_set,
        },
        "parts": {
            "words": "how many equal parts to cut the line from the whole to the next into, so that every fraction "
                     "falls on a cut: the least number that each fraction's denominator goes into evenly",
            "run": lambda xs: math.lcm(*(int(str(x).split("/")[-1]) for x in xs)),
        },
        "place": {
            "words": "the fraction's point, where a stretch of the line from one marked point to another is cut into "
                     "equal parts: the fraction falls on the cut that many of those parts past the stretch's start",
            "run": _place,
            "same": lambda v: str(_num(v)),
        },
    },
}
