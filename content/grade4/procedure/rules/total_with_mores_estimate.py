"""Grade 4: total_with_mores_estimate's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. All values are whole numbers; u is a place-value unit (a power of ten).
"""


def _wholes(v):
    """The whole numbers in a number or a list of them (an empty list holds none)."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return [v]
    if isinstance(v, list):
        return [n for x in v for n in _wholes(x)]
    raise ValueError(v)


def _unit(u):
    if isinstance(u, bool) or not isinstance(u, int) or u < 1 or str(u).rstrip("0") != "1":
        raise ValueError("not a place-value unit")
    return u


def _round(n, u):
    u = _unit(u)
    down = n - n % u
    return down + u if 2 * (n % u) >= u else down


def _round_parts(n, u):
    u = _unit(u)
    down = n - n % u
    return [down, u] if 2 * (n % u) >= u else [down]


def _estimate(a, ds, others, u):
    (a,) = _wholes(a)
    ra = _round(a, u)
    return ra + sum(ra + _round(d, u) for d in _wholes(ds)) + sum(_round(o, u) for o in _wholes(others))


RULES = {
    "total_with_mores_estimate": {
        "result": {
            "words": "the estimated total: the base amount, each difference and each other amount rounded to the "
                     "nearest unit (half-way rounds up); then the rounded base, the rounded base plus each rounded "
                     "difference, and the rounded other amounts, all added",
            "run": _estimate,
        },
        "round": {
            "words": "the number rounded to the nearest unit: the multiple of the unit at or below it, or the next "
                     "one up where what is left over is half the unit or more",
            "run": _round,
        },
        "round_parts": {
            "words": "the numbers to add to round the number to the nearest unit: the multiple of the unit at or "
                     "below it, and one more unit where what is left over is half the unit or more",
            "run": _round_parts,
        },
        "more": {
            "words": "the estimate of an amount that much more than the base: the rounded base plus the rounded "
                     "difference",
            "run": lambda a, d: a + d,
        },
    },
}
