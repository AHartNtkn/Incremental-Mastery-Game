"""Grade 4: frac_compare_common_numerator's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the problems' givens are: a whole number as
a number (or "1"), a fraction "7/12", a mixed number "4 4/10". A comparison is "<", "=" or ">", read as the first
number named (x, or what x was renamed to) against the second.

Its own step chooses a common numerator; the renamed fractions are then compared by frac_compare_same_part.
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


RULES = {
    "frac_compare_common_numerator": {
        "result": {
            "words": "how x compares with y: \"<\" when x is less, \">\" when x is greater, \"=\" when they are the "
                     "same number",
            "run": lambda x, y: _cmp(_q(x), _q(y)),
        },
        "common_numerator": {
            "words": "a common numerator for two fractions: any whole number that both numerators divide",
            "check": _common_multiple,
        },
    },
}
