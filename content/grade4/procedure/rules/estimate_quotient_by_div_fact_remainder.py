"""Grade 4: estimate_quotient_by_div_fact_remainder's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An estimate is a whole number.
"""


def _rounds(n):
    """n rounded to each place up to its own size: the multiples of 1, 10, 100, ... nearest n (halfway up)."""
    out, p = set(), 1
    while p <= n:
        out.add((n + p // 2) // p * p)
        p *= 10
    return out


def _estimate(result, a, b):
    """True where result is a whole number that a rounded to some place, divided by b rounded to some place, makes."""
    if isinstance(result, bool) or not isinstance(result, int):
        return False
    return any(rb and ra == result * rb for ra in _rounds(a) for rb in _rounds(b))


RULES = {
    "estimate_quotient_by_div_fact_remainder": {
        "result": {
            "words": "roughly how many times the second number fits into the first: the first rounded to some place "
                     "divided by the second rounded to some place, where that comes out a whole number",
            "check": _estimate,
        },
    },
}
