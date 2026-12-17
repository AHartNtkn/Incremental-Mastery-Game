"""Grade 4: frac_compare_as_mixed's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the problems' givens are: a whole number as
a number or "7", a fraction "7/12", a mixed number "4 4/10". A comparison is written "<", "=" or ">", read as the
first number against the second (a against b; x against y).
"""
from fractions import Fraction as _F


def _q(v):
    """A whole number, fraction or mixed number, as written, as an exact number."""
    if isinstance(v, bool) or not isinstance(v, (int, str)):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    parts = v.split()
    if len(parts) == 2 and "/" not in parts[0] and "/" in parts[1]:
        return int(parts[0]) + _F(parts[1])
    if len(parts) != 1:
        raise ValueError(v)
    return _F(parts[0])


def _parts(v):
    """(whole part, fractional part) of a whole number or a mixed number as written: the fractional part may be 0 or
    unreduced, but must be less than 1."""
    if isinstance(v, int) or (isinstance(v, str) and "/" not in v):
        return int(v), _F(0)
    ps = v.split()
    if len(ps) != 2:
        raise ValueError(v)  # a fraction is written as a mixed number first
    w, f = int(ps[0]), _F(ps[1])
    if not 0 <= f < 1:
        raise ValueError(v)
    return w, f


def _cmp(a, b):
    return "<" if a < b else ">" if a > b else "="


def _compare(a=None, b=None, wholes=None, parts=None):
    if wholes is None:
        wholes = _cmp(_parts(a)[0], _parts(b)[0])
    if wholes != "=":
        return wholes
    if parts is None:
        parts = _cmp(_parts(a)[1], _parts(b)[1])
    return parts


def _through(first, second):
    """a against b, from a against some number and b against the same number."""
    flip = {"<": ">", ">": "<", "=": "="}[second]  # the number against b
    if first == "=":
        return flip
    if flip in (first, "="):
        return first
    raise ValueError("the two comparisons don't settle it")


RULES = {
    "frac_compare_as_mixed": {
        "result": {
            "words": "how x compares with y, each written as a mixed number (or a whole number): \"<\", \"=\" or "
                     "\">\"; the greater whole part is the greater number, and where the whole parts are equal the "
                     "greater fractional part is",
            "run": lambda x, y: _cmp(_q(x), _q(y)),
        },
        "wholes": {
            "words": "how the whole part of mixed number a compares with the whole part of mixed number b (a whole "
                     "number is its own whole part): \"<\", \"=\" or \">\"",
            "run": lambda a, b: _cmp(_parts(a)[0], _parts(b)[0]),
        },
        "compare": {
            "words": "how mixed number a compares with mixed number b (a whole number is a mixed number with no "
                     "fractional part): where their whole parts differ, as the whole parts compare; where the whole "
                     "parts are equal, as the fractional parts compare. A step may work on the comparison of the "
                     "whole parts (wholes) or of the fractional parts (parts) found before, instead of finding it "
                     "itself",
            "run": _compare,
        },
        "through": {
            "words": "how a compares with b, from how a compares with some number (first) and how b compares with "
                     "the same number (second), where those settle it: a above the number and b not above it means "
                     "a is greater; a below it and b not below it means a is less; both equal to it means equal",
            "run": _through,
        },
    },
}
