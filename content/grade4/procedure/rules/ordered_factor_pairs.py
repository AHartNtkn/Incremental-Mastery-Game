"""Grade 4: ordered_factor_pairs's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

A pair is a list of two whole numbers [a, b] with a × b the number; a list of pairs is in any order, each pair once.
"""
import math as _math


def _whole(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError(n)
    return n


def _both_orders(pairs):
    out = []
    for a, b in pairs:
        if _whole(a) * _whole(b) != pairs[0][0] * pairs[0][1]:
            raise ValueError("the pairs don't all have the same product")
        out.append([a, b])
        if a != b:
            out.append([b, a])
    return out


def _ordered(n):
    n = _whole(n)
    return _both_orders([[k, n // k] for k in range(1, _math.isqrt(n) + 1) if n % k == 0])


def _same(ps):
    """Pairs in any order (a pair listed twice stays twice, so it doesn't match a list of each pair once)."""
    return sorted([p[0], p[1]] for p in ps)


RULES = {
    "ordered_factor_pairs": {
        "result": {
            "words": "every ordered pair of whole numbers whose product is n: each factor pair once each way round, "
                     "and a pair of two equal numbers once",
            "run": _ordered,
            "same": _same,
        },
        "both_orders": {
            "words": "the factor pairs of a number, each written both ways round (a pair of two equal numbers once)",
            "run": _both_orders,
            "same": _same,
        },
    },
}
