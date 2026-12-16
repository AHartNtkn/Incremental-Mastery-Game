"""Grade 4: equiv_all's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", as the problems write it; whether they
are all equal is true or false.
"""
import re as _re


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(f"not a fraction: {x!r}")
    return int(m[1]), int(m[2])


def _all_equal(xs):
    fs = [_frac(x) for x in xs]
    if not fs:
        raise ValueError("no fractions")
    n, d = fs[0]
    return all(a * d == n * b for a, b in fs)


RULES = {
    "equiv_all": {
        "result": {
            "words": "true if every fraction in the list has the same value as every other, false if any two differ",
            "run": _all_equal,
        },
        "conclude": {
            "words": "the fractions, each found equal to one same fraction: true, since they then all have that one "
                     "value; false if any of them has another value",
            "run": _all_equal,
        },
    },
}
