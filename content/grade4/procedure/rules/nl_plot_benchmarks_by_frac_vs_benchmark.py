"""Grade 4: nl_plot_benchmarks_by_frac_vs_benchmark's step rules (P step 3, "Each step's rule"; format and checker
in procedure/rules.py).

Written by job 3 from the divided solutions. A number is a whole number, a fraction "7/12" or a mixed number
"1 3/8". A point marked on the line is named by the number at it, so the fractions marked are written as the list of
their points, in any order and any form equal to them. A comparison is "<", "=" or ">", the first number against
the second.
"""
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


def _cmp(a, b):
    return {-1: "<", 0: "=", 1: ">"}[(a > b) - (a < b)]


def _points(w, xs):
    """The fractions' points, each of which must lie between the whole w and the next whole."""
    if any(not w <= _num(x) <= w + 1 for x in xs):
        raise ValueError((w, xs))
    return list(xs)


def _half_of(q):
    """The half-way point between the wholes q lies between."""
    return (q.numerator // q.denominator) + _F(1, 2)


def _side(x):
    """Which side of the half-way mark x falls on, read from how far its fraction part is from a whole."""
    q = _num(x)
    return _cmp(q, _half_of(q))


def _chain(x, y, y_side):
    """x against the half-way mark, from x against y and y against the same half-way mark, where that settles it."""
    qx, qy = _num(x), _num(y)
    if _half_of(qx) != _half_of(qy):
        raise ValueError((x, y))
    xy = _cmp(qx, qy)
    if xy == y_side or xy == "=":
        return y_side
    if y_side == "=":
        return xy
    raise ValueError("x against y and y against the half-way mark don't settle x against it")


def _place(x, side):
    """x's point, put on the side of the half-way mark found for it."""
    if side != _side(x):
        raise ValueError("the side found isn't x's side of the half-way mark")
    return x


def _same_set(v):
    return sorted(str(_num(x)) for x in (v if isinstance(v, list) else [v]))


RULES = {
    "nl_plot_benchmarks_by_frac_vs_benchmark": {
        "result": {
            "words": "each fraction's point on the line between the wholes, on its side of the half-way mark: the "
                     "points, named by their numbers, in any order",
            "run": _points,
            "same": _same_set,
        },
        "side": {
            "words": "which side of the half-way mark between its wholes the mixed number falls on, against that "
                     "mark: \"<\" where its fraction part is less than one half, \"=\" where it is one half, \">\" "
                     "where it is more",
            "run": _side,
        },
        "place": {
            "words": "a number's point, from the number and which side of the half-way mark it falls on: the point on "
                     "that side of the mark, between the wholes, named by its number",
            "run": _place,
            "same": _same_set,
        },
        "chain": {
            "words": "which side of the half-way mark a number falls on, from where it falls against another number "
                     "and where that number falls against the half-way mark: before a number that is before the "
                     "mark is before it too, after a number after the mark is after it too",
            "run": _chain,
        },
    },
}
