"""Grade 4: frac_compare_common_denominator's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the problems' givens are: a whole number as
a number (or "1"), a fraction "7/12", a mixed number "4 4/10". A comparison is "<", "=" or ">", read as the first
number named (x, or what x was renamed to) against the second.

Its own steps choose a common denominator, and carry the comparison of the renamed numbers back to x and y.
"""
from fractions import Fraction as _F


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


def _common_multiple(result, a, b):
    return isinstance(result, int) and not isinstance(result, bool) and result > 0 and result % a == 0 \
        and result % b == 0


def _renamed(x, y, renamed, comparison):
    """renamed: numbers equal to x and y, in that order; comparison: how they compare."""
    rx, ry = renamed
    if _q(rx) != _q(x) or _q(ry) != _q(y) or _cmp(_q(rx), _q(ry)) != comparison:
        raise ValueError(renamed)
    return comparison


RULES = {
    "frac_compare_common_denominator": {
        "result": {
            "words": "how x compares with y: \"<\" when x is less, \">\" when x is greater, \"=\" when they are the "
                     "same number",
            "run": lambda x, y: _cmp(_q(x), _q(y)),
        },
        "common_denominator": {
            "words": "a common denominator for two fractions: any whole number that both denominators divide",
            "check": _common_multiple,
        },
        "common_in_lists": {
            "words": "a common denominator read from lists of multiples of the two denominators: a number that is in "
                     "both lists",
            "check": lambda result, xs, ys: result in xs and result in ys,
        },
        "renamed": {
            "words": "two numbers compare as numbers equal to them compare",
            "run": _renamed,
        },
    },
}
