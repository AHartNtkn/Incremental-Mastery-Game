"""Grade 4: rect_side_from_area's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Lengths and areas are plain numbers (the givens fix their units); a
length that isn't whole is a mixed number "25 1/3", and a part less than one a fraction "1/3". A step that only sets
up a calculation for a later step produces the list of values that calculation works on.
"""
from fractions import Fraction as _F


def _val(v):
    """An exact number from a value: 12, "1/3" or "25 1/3"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if " " in s:
            w, f = s.split(" ")
            return int(w) + _F(f)
        return _F(s)
    raise ValueError(v)


def _out(q):
    """An exact number as the problems write it: a whole number, a fraction "n/d" below one, else "w n/d"."""
    q = _F(q)
    if q.denominator == 1:
        return int(q)
    w = q.numerator // q.denominator
    f = q - w
    return f"{f.numerator}/{f.denominator}" if w == 0 else f"{w} {f.numerator}/{f.denominator}"


def _same(v):
    return str(_val(v))


def _other(area, side):
    if area <= 0 or side <= 0:
        raise ValueError("a rectangle's area and side are positive")
    return _out(_F(area) / side)


def _result(side, A=None, area=None):
    if (A is None) == (area is None):
        raise ValueError("one area")
    return _other(A if area is None else area, side)


RULES = {
    "rect_side_from_area": {
        "result": {
            "words": "the other side: the area divided by the given side, what is left over shared out as a "
                     "fraction of a unit",
            "run": _result,
            "same": _same,
        },
        "setup": {
            "words": "the area and the given side, the two numbers to divide (or the product and the known factor of "
                     "area = side × other side), in that order",
            "run": lambda area, side: [area, side],
        },
        "quotient": {
            "words": "the area divided by the given side",
            "run": _other,
            "same": _same,
        },
        "share_left": {
            "words": "the area left over once the whole units of length are found, cut into as many equal parts as "
                     "the given side is long: the length one part adds, what is left divided by the side",
            "run": lambda left, side: _out(_F(left) / side),
            "same": _same,
        },
        "join": {
            "words": "the whole units of length and the fraction of a unit the leftover area adds: the length they "
                     "make together",
            "run": lambda whole, part: _out(_val(whole) + _val(part)),
            "same": _same,
        },
    },
}
