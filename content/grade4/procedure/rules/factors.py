"""Grade 4: factors's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number's factors are a list of whole numbers, each once, in any order;
a factor pair is a list of two whole numbers [a, b] with a × b the number. Whether a number is a factor is true or
false.
"""
import math as _math


def _whole(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError(n)
    return n


def _factors(n):
    n = _whole(n)
    return [k for k in range(1, n + 1) if n % k == 0]


def _same_set(v):
    return sorted(set(v))


def _from_pairs(pairs, more=()):
    return sorted({x for p in pairs for x in p} | set(more))


def _rest(pairs, tried):
    """The factors not in the pairs found, once every number up to the square root of the number is in a pair or
    has been tried. The number is the product of any pair."""
    n = _whole(pairs[0][0] * pairs[0][1])
    if any(a * b != n for a, b in pairs):
        raise ValueError("pairs of different numbers")
    known = {x for p in pairs for x in p} | {int(k) for k in tried}
    if any(k not in known for k in range(1, _math.isqrt(n) + 1)):
        raise ValueError("not every number up to the square root has been tried")
    found = {x for p in pairs for x in p}
    return [k for k in _factors(n) if k not in found]


RULES = {
    "factors": {
        "result": {
            "words": "every factor of n: each whole number that divides n with no remainder, 1 and n included, once",
            "run": _factors,
            "same": _same_set,
        },
        "from_pairs": {
            "words": "the numbers in the factor pairs (and any further factors found), each once",
            "run": _from_pairs,
            "same": _same_set,
        },
        "trial": {
            "words": "whether k is a factor of n: true if n ÷ k leaves no remainder, false if it leaves one",
            "run": lambda k, n: _whole(n) % _whole(k) == 0,
        },
        "rest": {
            "words": "once every whole number up to the last one whose square is at most the number is either in a "
                     "factor pair found or has been tried: the factors that are in no pair found (none, since each "
                     "factor above that point is the partner of one below it)",
            "run": _rest,
            "same": _same_set,
        },
    },
}
