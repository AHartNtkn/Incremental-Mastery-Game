"""Grade 4: equiv_into_parts's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", as the problems write it; a whole number
is a number.
"""
import re as _re


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(f"not a fraction: {x!r}")
    return int(m[1]), int(m[2])


def _cut(x, p):
    n, d = _frac(x)
    if not isinstance(p, int) or isinstance(p, bool) or n == 0 or p % n:
        raise ValueError(f"{p} is not a multiple of {n}")
    return p // n


def _result(x, p):
    n, d = _frac(x)
    k = _cut(x, p)
    return f"{n * k}/{d * k}"


RULES = {
    "equiv_into_parts": {
        "result": {
            "words": "the fraction with the number of pieces as its numerator and the same value: each unit cut into "
                     "(pieces ÷ numerator) equal parts, numerator and denominator both times that",
            "run": _result,
            "same": _frac,
        },
        "cut": {
            "words": "how many equal parts each unit of the fraction is cut into so that its selected units make the "
                     "number of pieces: the number of pieces divided by the numerator",
            "run": _cut,
        },
    },
}
