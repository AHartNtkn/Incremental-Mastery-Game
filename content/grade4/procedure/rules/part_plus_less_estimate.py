"""Grade 4: part_plus_less_estimate's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Numbers are whole numbers. The skill's own step works on the two amounts already rounded.
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ValueError(v)
    return v


def _round(n, u):
    """n to the nearest multiple of u, halfway rounding up."""
    if _whole(u) == 0:
        raise ValueError(u)
    return (2 * _whole(n) + u) // (2 * u) * u


def _second(a, d):
    if _whole(d) > _whole(a):
        raise ValueError("the difference is more than the amount")
    return a - d


RULES = {
    "part_plus_less_estimate": {
        "result": {
            "words": "the two amounts together, estimated: a and d each rounded to the nearest u (halfway rounding "
                     "up), then rounded a added to rounded a less rounded d",
            "run": lambda a, d, u: _round(a, u) + _second(_round(a, u), _round(d, u)),
        },
        "second": {
            "words": "the second amount, estimated from the rounded amounts: the rounded first amount less the "
                     "rounded difference",
            "run": _second,
        },
    },
}
