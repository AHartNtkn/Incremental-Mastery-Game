"""Grade 4: whole_run_sum_by_divide's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The givens are n, the last number, and start, 0 or 1. A pair of numbers
is [first, last]. The method ends in a division by 2, whose result is [quotient, remainder]; a quotient alone means a
remainder of 0, which it always is here.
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
    n, s = _w(n), _start(start)
    return [[s, n], n - s + 1]


def _same(v):
    if isinstance(v, list) and len(v) == 2 and v[1] == 0:
        return v[0]
    return v


RULES = {
    "whole_run_sum_by_divide": {
        "result": {
            "words": "the sum of all whole numbers from the start up to n: twice the sum, worked out as pairs, "
                     "divided by 2",
            "run": _sum,
            "same": _same,
        },
        "reverse_pairs": {
            "words": "the run written forwards and, under it, backwards: each column is a pair, the first number and "
                     "the last; there are as many pairs as numbers in the run",
            "run": _reverse_pairs,
        },
    },
}
