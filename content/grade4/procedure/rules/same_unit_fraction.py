"""Grade 4: same_unit_fraction's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", as the problems write it. A solution may
give the unit fraction once, or once for each of the two fractions; either way it is the one unit fraction.
"""
import re as _re
from fractions import Fraction as _F


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(x)
    return _F(int(m[1]), int(m[2]))


def _unit_fraction(x, y):
    a, b = _frac(x), _frac(y)
    if a != b or a.numerator != 1:
        raise ValueError((x, y))
    return f"1/{a.denominator}"


def _same(v):
    """The unit fraction, written with numerator 1, whether given once or once per fraction."""
    vs = v if isinstance(v, list) else [v]
    out = {str(x).replace(" ", "") for x in vs}
    if len(out) != 1 or not next(iter(out)).startswith("1/"):
        raise ValueError(v)
    return out.pop()


RULES = {
    "same_unit_fraction": {
        "result": {
            "words": "the unit fraction both fractions equal, written with numerator 1",
            "run": _unit_fraction,
            "same": _same,
        },
        "agree": {
            "words": "the unit fraction that the two fractions, each written in its largest units, both are",
            "run": lambda first, second: _unit_fraction(first, second),
        },
    },
}
