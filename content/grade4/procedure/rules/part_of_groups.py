"""Grade 4: part_of_groups's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

A fraction is written "j/k". The skill's one step is its whole solution, so it has only its result.
"""
from fractions import Fraction as _F


def _count(v):
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ValueError(v)
    return v


def _part(k, j):
    if _count(k) == 0 or _count(j) > k:
        raise ValueError((k, j))
    return f"{j}/{k}"


RULES = {
    "part_of_groups": {
        "result": {
            "words": "the fraction of the whole that j of k equal groups make: j over k (any equal fraction counts)",
            "run": _part,
            "same": lambda v: str(_F(v)),
        },
    },
}
