"""Grade 4: equiv_reduce_by_common_factor_among's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", as the problems write it; a whole number
is a number. The method finds the factors both of the fraction's numbers share by testing candidates (a step of
common_factor_among), then divides by the greatest.
"""
import re as _re
from math import gcd as _gcd


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(f"not a fraction: {x!r}")
    return int(m[1]), int(m[2])


def _divide(x, k):
    n, d = _frac(x)
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or n % k or d % k:
        raise ValueError(f"{k} doesn't divide both {n} and {d}")
    return f"{n // k}/{d // k}"


RULES = {
    "equiv_reduce_by_common_factor_among": {
        "result": {
            "words": "the fraction in the largest units: its numerator and denominator each divided by their "
                     "greatest common factor",
            "run": lambda x: _divide(x, _gcd(*_frac(x))),
            "same": _frac,
        },
        "divide": {
            "words": "the fraction whose numerator and denominator are the fraction's numerator and denominator, each "
                     "divided by the greatest of the factors they share",
            "run": _divide,
            "same": _frac,
        },
    },
}
