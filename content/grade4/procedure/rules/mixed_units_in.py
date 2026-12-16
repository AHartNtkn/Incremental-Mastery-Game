"""Grade 4: mixed_units_in's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d" and a mixed number "w n/d", as the
problems' givens write them; a unit is named in words ("tenths", "hundredths"). A count of a unit fraction is
written as that count over the unit's denominator: 23 tenths is "23/10".
"""
import re as _re
from fractions import Fraction as _F

_DEN = {"halves": 2, "thirds": 3, "fourths": 4, "quarters": 4, "fifths": 5, "sixths": 6, "eighths": 8,
        "tenths": 10, "twelfths": 12, "hundredths": 100, "thousandths": 1000}


def _value(x):
    m = _re.fullmatch(r"\s*(?:(\d+)\s+)?(\d+)/(\d+)\s*", str(x))
    if isinstance(x, int) and not isinstance(x, bool):
        return _F(x)
    if not m or int(m[3]) == 0:
        raise ValueError(f"not a mixed number: {x!r}")
    return int(m[1] or 0) + _F(int(m[2]), int(m[3]))


def _units_in(x, u):
    d = _DEN[u]
    n = _value(x) * d
    if n.denominator != 1:
        raise ValueError(f"{x!r} is not a whole number of {u}")
    return f"{int(n)}/{d}"


def _wholes(w, u):
    if isinstance(w, bool) or not isinstance(w, int) or w < 0:
        raise ValueError(w)
    d = _DEN[u]
    return [f"{d}/{d}"] * w


RULES = {
    "mixed_units_in": {
        "result": {
            "words": "how many of the unit fraction make the mixed number, written as that count over the unit's "
                     "denominator: the whole number in the unit, plus the fraction part in the unit",
            "run": _units_in,
            "same": lambda v: _re.sub(r"\s+", "", str(v)),
        },
        "wholes": {
            "words": "the whole number part as that many wholes, each written as the unit's denominator over "
                     "itself, to be added",
            "run": _wholes,
        },
    },
}
