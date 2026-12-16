"""Grade 4: rest_in_unit's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", as the problems write it. Every step is a
step of another skill, so the skill has only its result.
"""
import re as _re
from fractions import Fraction as _F


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(x)
    return _F(int(m[1]), int(m[2]))


def _result(x, d):
    rest = 1 - _frac(x)
    if rest < 0 or not isinstance(d, int) or d < 1 or (rest * d).denominator != 1:
        raise ValueError((x, d))
    return f"{int(rest * d)}/{d}"


RULES = {
    "rest_in_unit": {
        "result": {
            "words": "one whole less the fraction, written as a fraction with the given denominator",
            "run": _result,
        },
    },
}
