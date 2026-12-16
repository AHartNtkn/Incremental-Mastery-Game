"""Grade 4: frac_add_unlike's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. frac_add_unlike has no steps of its own: its solutions use other skills
whole (renaming a fraction with the other's denominator, then adding like fractions). A fraction is written "7/12", a
mixed number "4 4/10"; the sum may be written in any form equal to it.
"""
from fractions import Fraction as _F
from math import lcm as _lcm


def _q(v):
    """A whole number, fraction or mixed number, as written, as an exact number."""
    if isinstance(v, bool) or not isinstance(v, (int, str)):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    parts = v.split()
    if len(parts) == 2 and "/" not in parts[0] and "/" in parts[1]:
        return int(parts[0]) + _F(parts[1])
    if len(parts) != 1:
        raise ValueError(v)
    return _F(parts[0])


def _den(v):
    return int(v.split("/")[1])


def _sum(xs):
    d = _lcm(*(_den(x) for x in xs))
    return f"{int(sum(_q(x) for x in xs) * d)}/{d}"


RULES = {
    "frac_add_unlike": {
        "result": {
            "words": "the sum of the fractions, as a fraction over the least common multiple of their "
                     "denominators (any form equal to it counts)",
            "run": _sum,
            "same": lambda v: str(_q(v)),
        },
    },
}
