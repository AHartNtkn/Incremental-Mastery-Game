"""Grade 4: frac_compare_common_denominator_by_mixed_sub's step rules (P step 3, "Each step's rule"; format and
checker in procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the problems' givens are: a whole number as
a number (or "1"), a fraction "7/12", a mixed number "4 4/10". A comparison is "<", "=" or ">", read as the first
number named (x, or what x was renamed to) against the second.

Its own step carries the comparison of what each number has beyond its whole number of ones back to x and y.
"""
from fractions import Fraction as _F
import math


def _q(v):
    """The exact value of a whole number, a fraction "n/d" or a mixed number "w n/d"."""
    if isinstance(v, bool) or not isinstance(v, (int, str)):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    p = v.split()
    if len(p) == 2 and "/" not in p[0] and "/" in p[1]:
        return int(p[0]) + _F(p[1])
    if len(p) != 1:
        raise ValueError(v)
    return _F(p[0])


def _cmp(a, b):
    return "<" if a < b else ">" if a > b else "="


def _comparison(c):
    if c not in ("<", "=", ">"):
        raise ValueError(c)
    return c


def _whole(v):
    """The whole number of ones in a number (for a fraction more than 1, the ones it makes)."""
    return math.floor(_q(v))


def _same_whole(x, y, parts):
    if _whole(x) != _whole(y):
        raise ValueError("different whole parts")
    return _comparison(parts)


RULES = {
    "frac_compare_common_denominator_by_mixed_sub": {
        "result": {
            "words": "how x compares with y: \"<\" when x is less, \">\" when x is greater, \"=\" when they are the "
                     "same number",
            "run": lambda x, y: _cmp(_q(x), _q(y)),
        },
        "same_whole": {
            "words": "two numbers with the same whole number of ones compare as the parts of them beyond those ones "
                     "(their fractional parts, renamed or not) compare",
            "run": _same_whole,
        },
    },
}
