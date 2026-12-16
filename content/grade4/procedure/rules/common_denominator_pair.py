"""Grade 4: common_denominator_pair's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. common_denominator_pair has no steps of its own: its solutions use other
skills whole. Any common denominator is right.
"""
from fractions import Fraction as _F


def _ok(result, x, y):
    if not (isinstance(result, list) and len(result) == 2 and all(isinstance(r, str) for r in result)):
        return False
    try:
        (n1, d1), (n2, d2) = (tuple(int(p) for p in r.split("/")) for r in result)
    except ValueError:
        return False
    return d1 == d2 and _F(n1, d1) == _F(x) and _F(n2, d2) == _F(y)


RULES = {
    "common_denominator_pair": {
        "result": {
            "words": "a fraction equal to x and a fraction equal to y, in that order, both with one denominator (any "
                     "common multiple of x's and y's denominators)",
            "check": _ok,
        },
    },
}
