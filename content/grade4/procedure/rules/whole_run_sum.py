"""Grade 4: whole_run_sum's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The givens are n, the last number, and start, 0 or 1. A pair of numbers
is [first, last]; a product still to be worked out is the list of its factors ([5, 11] is 5 × 11), and a product
still to be halved is [[factors], 2].
"""


def _w(v):
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ValueError(v)
    return v


def _start(s):
    s = _w(int(s))
    if s not in (0, 1):
        raise ValueError(s)
    return s


def _sum(n, start):
    n, s = _w(n), _start(start)
    return n * (n + 1) // 2 if n >= s else 0


def _reverse_pairs(n, start):
    """The run written forwards and backwards, number under number: each column is a pair adding to start + n, and
    there is one pair for each number in the run."""
    n, s = _w(n), _start(start)
    return [[s, n], n - s + 1]


def _fold_pairs(n, start):
    """The run's numbers paired from the two ends inwards: how many pairs, what each pair adds to, and the middle
    number left without a pair (0 when every number has one)."""
    n, s = _w(n), _start(start)
    count = n - s + 1
    left = (s + n) // 2 if count % 2 else 0
    return [[count // 2, s + n], left]


def _over_two(pairs, each):
    """The run's sum taken twice is pairs × each, so the run's sum is (pairs × each) ÷ 2."""
    return [[_w(pairs), _w(each)], 2]


def _halve_factor(expr):
    """(p × q) ÷ 2 worked out by halving whichever factor is even (the first, if both are)."""
    (p, q), two = expr
    if two != 2:
        raise ValueError(expr)
    p, q = _w(p), _w(q)
    if p % 2 == 0:
        return [p // 2, q]
    if q % 2 == 0:
        return [p, q // 2]
    raise ValueError("neither factor is even")


RULES = {
    "whole_run_sum": {
        "result": {
            "words": "the sum of all whole numbers from the start up to n",
            "run": _sum,
        },
        "reverse_pairs": {
            "words": "the run written forwards and, under it, backwards: each column is a pair, the first number and "
                     "the last; there are as many pairs as numbers in the run",
            "run": _reverse_pairs,
        },
        "fold_pairs": {
            "words": "the run's numbers paired from the two ends inwards (first with last, second with second-last, "
                     "...): how many pairs and what each adds to, and the middle number left without a pair (0 when "
                     "every number has one)",
            "run": _fold_pairs,
        },
        "over_two": {
            "words": "twice the run's sum is the number of pairs times what each pair adds to, so the run's sum is "
                     "that product divided by 2",
            "run": _over_two,
        },
        "halve_factor": {
            "words": "a product of two factors divided by 2, written as the product with the even factor halved (the "
                     "first, if both are even)",
            "run": _halve_factor,
        },
    },
}
