"""Grade 4: frac_compare_common_numerator_by_mixed_sub's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the problems' givens are: a whole number as
a number (or "1"), a fraction "7/12", a mixed number "4 4/10". A comparison is "<", "=" or ">", read as the first
number named (x, or what x was renamed to) against the second.

Its own steps compare how many parts make a whole, compare the two gaps up to the next whole number, and
carry that comparison back to x and y.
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


def _comparison(c):
    if c not in ("<", "=", ">"):
        raise ValueError(c)
    return c


def _nd(v):
    """A fraction "n/d" as written, as (n, d)."""
    if not isinstance(v, str) or v.count("/") != 1 or " " in v.strip():
        raise ValueError(v)
    n, d = (int(t) for t in v.split("/"))
    if d == 0:
        raise ValueError(v)
    return n, d


def _flip(c):
    return {"<": ">", ">": "<", "=": "="}[_comparison(c)]


def _from_gaps(x_gap, y_gap, gaps):
    if _cmp(_q(x_gap), _q(y_gap)) != gaps:
        raise ValueError("the comparison isn't of the two gaps")
    return _flip(gaps)


RULES = {
    "frac_compare_common_numerator_by_mixed_sub": {
        "result": {
            "words": "how x compares with y: \"<\" when x is less, \">\" when x is greater, \"=\" when they are the "
                     "same number",
            "run": lambda x, y: _cmp(_q(x), _q(y)),
        },
        "part_counts": {
            "words": "how many equal parts make one whole for each of two fractions, compared: the two denominators "
                     "compared",
            "run": lambda x, y: _cmp(_nd(x)[1], _nd(y)[1]),
        },
        "compare": {
            "words": "how the first gap compares with the second",
            "run": lambda x, y: _cmp(_q(x), _q(y)),
        },
        "from_gaps": {
            "words": "two numbers just below the same whole number, given how far each falls short of it and how "
                     "those gaps compare: the one with the larger gap is the smaller, so the numbers compare as the "
                     "gaps reversed",
            "run": _from_gaps,
        },
    },
}
