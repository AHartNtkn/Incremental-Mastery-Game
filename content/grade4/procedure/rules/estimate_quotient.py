"""Grade 4: estimate_quotient's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An estimate is a whole number. The method rounds both numbers and
finds how many times the rounded second fits into the rounded first, whether by a division fact or by multiplying
the rounded second and matching it to the rounded first; the matching step is the one own rule.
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


def _ten_times(a, ten_times):
    if a != ten_times:
        raise ValueError("the rounded first number is not ten times the rounded second")
    return 10


RULES = {
    "estimate_quotient": {
        "result": {
            "words": "roughly how many times the second number fits into the first: the first rounded to some place "
                     "divided by the second rounded to some place, where that comes out a whole number",
            "check": _estimate,
        },
        "ten_times": {
            "words": "the rounded first number and ten times the rounded second: where they are equal, the first is "
                     "about 10 times the second",
            "run": _ten_times,
        },
    },
}
