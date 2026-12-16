"""Grade 4: total_with_mores_estimate_by_round's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The givens are whole numbers: the base amount a, the differences ds
(each amount that much more than a), the other amounts, and the place-value unit u to round to. The skill has no
steps of its own: it rounds with round and adds with sum, so it has only its result.
"""


def _round(n, u):
    """n to the nearest multiple of u, half-way rounding up."""
    if u <= 0:
        raise ValueError(u)
    return (2 * n + u) // (2 * u) * u


def _estimate(a, ds, others, u):
    ra = _round(a, u)
    return ra + sum(ra + _round(d, u) for d in ds) + sum(_round(x, u) for x in others)


RULES = {
    "total_with_mores_estimate_by_round": {
        "result": {
            "words": "the estimated total: the base amount, each difference and each other amount rounded to the "
                     "nearest multiple of the unit (half-way rounds up); each larger amount is the rounded base plus "
                     "its rounded difference; the rounded base, the larger amounts and the rounded other amounts "
                     "added",
            "run": _estimate,
        },
    },
}
