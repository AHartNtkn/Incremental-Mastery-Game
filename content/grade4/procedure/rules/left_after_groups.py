"""Grade 4: left_after_groups's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number is written the way the problems' givens are: a whole number as
a number, a fraction "1/4", a mixed number "2 1/4". A subtraction split into a subtraction of whole numbers and a
fraction still to take away is [[the whole numbers], the fraction].
"""
from fractions import Fraction as _F


def _val(v):
    """An exact number from a value as the problems write it: 12, "1,000", "4.50", "3/4" or "1 1/3"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, (int, _F)):
        return _F(v)
    if isinstance(v, float):
        return _F(str(v))
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if " " in s:
            w, f = s.split(" ")
            return int(w) + _F(f)
        return _F(s)
    raise ValueError(v)


def _out(q):
    """An exact number as the problems write it: a whole number, else a fraction "n/d"."""
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _num_same(v):
    return str(_val(v))


def _left(start, k, x):
    return _out(_val(start) - _val(k) * _val(x))


def _split(a, b):
    a, q = _val(a), _val(b)
    w = q.numerator // q.denominator
    if a.denominator != 1 or w == 0 or w == q:
        raise ValueError("not a whole number less a mixed number")
    return [[int(a), w], _out(q - w)]


RULES = {
    "left_after_groups": {
        "result": {
            "words": "what is left of the start amount once k groups of size x are taken from it: the start amount "
                     "less k times x, in any form equal to it",
            "run": _left,
            "same": _num_same,
        },
        "split": {
            "words": "a whole number a less a mixed number b: the subtraction of b's whole number from a, then b's "
                     "fraction still to be taken from what that leaves",
            "run": _split,
        },
    },
}
