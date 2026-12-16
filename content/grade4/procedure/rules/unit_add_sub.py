"""Grade 4: unit_add_sub's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A whole number is a JSON number; a count of one place-value unit is a
record keyed by the unit's value, {"1000": 405} for 405 thousands. The skill's problems give a and b and ask for
a + b or for a - b; which one is asked isn't among the givens, so the result rule takes either. A count of a unit
and the number it makes are the same result.
"""
from fractions import Fraction as _F


def _val(x):
    """The number a value is: a whole number, or counts of place-value units."""
    if isinstance(x, bool):
        raise ValueError(x)
    if isinstance(x, int):
        return _F(x)
    if isinstance(x, dict) and x:
        return sum(_F(u) * c for u, c in x.items())
    raise ValueError(x)


def _one_unit(x):
    """(unit, count) of a count of one place-value unit."""
    if not isinstance(x, dict) or len(x) != 1:
        raise ValueError(x)
    (u, c), = x.items()
    if isinstance(c, bool) or not isinstance(c, int) or c < 0:
        raise ValueError(x)
    return _F(u), c


def _result_check(result, a, b):
    v = _val(result)
    return v >= 0 and v in (_val(a) + _val(b), _val(a) - _val(b))


def _counts_check(result, a, b):
    """The counts of one unit added, or the second taken from the first, as a count of that unit."""
    (ua, ca), (ub, cb), (ur, cr) = _one_unit(a), _one_unit(b), _one_unit(result)
    if not ua == ub == ur:
        return False
    return cr in (ca + cb, ca - cb)


RULES = {
    "unit_add_sub": {
        "result": {
            "words": "a + b (or a - b): both read as counts of the same place-value unit, the counts added (or the "
                     "second taken from the first), and that many of the unit written as a number",
            "check": _result_check,
        },
        "counts": {
            "words": "two counts of the same place-value unit: their sum (or the second taken from the first), as a "
                     "count of that unit",
            "check": _counts_check,
        },
    },
}
