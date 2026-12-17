"""Grade 4: whole_run_sum_fold's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The givens are n, the last number, and start, 0 or 1.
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


def _fold_pairs(n, start):
    """The run's numbers paired from the two ends inwards: how many pairs, what each pair adds to, and the middle
    number left without a pair (0 when every number has one)."""
    n, s = _w(n), _start(start)
    count = n - s + 1
    left = (s + n) // 2 if count % 2 else 0
    return [[count // 2, s + n], left]


RULES = {
    "whole_run_sum_fold": {
        "result": {
            "words": "the sum of all whole numbers from the start up to n",
            "run": _sum,
        },
        "fold_pairs": {
            "words": "the run's numbers paired from the two ends inwards (first with last, second with second-last, "
                     "...): how many pairs and what each adds to, and the middle number left without a pair (0 when "
                     "every number has one)",
            "run": _fold_pairs,
        },
    },
}
