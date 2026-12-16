"""Grade 4: factor_pairs_by_divides_test's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A factor pair is a list of two whole numbers [a, b] with a × b the
number; a number's factor pairs are a list of pairs, each pair once, in any order and either way round. Whether a
number is a factor is true or false.
"""
import math as _math


def _whole(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError(n)
    return n


def _pairs(n):
    n = _whole(n)
    return [[k, n // k] for k in range(1, _math.isqrt(n) + 1) if n % k == 0]


def _same_pairs(ps):
    return sorted({tuple(sorted(p)) for p in ps})


def _trial(k, n):
    return _whole(n) % _whole(k) == 0


def _collect(n, pairs, tested):
    """Every factor pair, once every number up to the one whose square passes n has been tried: the pairs found, and
    each tried number that divides n with its partner n ÷ it."""
    n = _whole(n)
    tried = {p[0] for p in pairs} | {p[1] for p in pairs} | {int(k) for k in tested}
    if any(k not in tried for k in range(1, _math.isqrt(n) + 1)):
        raise ValueError("not every number up to the square root has been tried")
    return [list(p) for p in pairs] + [[int(k), n // int(k)] for k, yes in tested.items() if yes]


RULES = {
    "factor_pairs_by_divides_test": {
        "result": {
            "words": "every factor pair of n: each pair of whole numbers whose product is n, once",
            "run": _pairs,
            "same": _same_pairs,
        },
        "trial": {
            "words": "whether k is a factor of n: true if n ÷ k leaves no remainder, false if it leaves one",
            "run": _trial,
        },
        "collect": {
            "words": "once every whole number from 1 up to the last one whose square is at most n has been tried: "
                     "the factor pairs already found, and each tried number that is a factor paired with n divided by "
                     "it",
            "run": _collect,
            "same": _same_pairs,
        },
    },
}
