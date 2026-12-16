"""Grade 4: pattern_fill_by_more_by's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

The terms are given as a list with null for each missing term. Numbers are whole numbers; a number written as counts
of place-value units is a record {the place's value: count} ({"10000": 3, "1000": 10}). The change per step is a
whole number, less than 0 for a pattern that goes down.
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, int):
        raise ValueError(v)
    return v


def _fill(terms):
    """The missing terms, in order: the change per step from the first two terms given, applied at each gap."""
    known = [(i, _whole(t)) for i, t in enumerate(terms) if t is not None]
    if len(known) < 2:
        raise ValueError("fewer than two terms given")
    (i, a), (j, b) = known[0], known[1]
    step, r = divmod(b - a, j - i)
    if r:
        raise ValueError("the terms don't change by a whole number each step")
    if any(t != a + (k - i) * step for k, t in known):
        raise ValueError("the terms don't change by one amount each step")
    return [a + (k - i) * step for k, t in enumerate(terms) if t is None]


def _take(counts, d):
    """A number written as counts of place-value units, with d taken from the place of d."""
    if _whole(d) <= 0:
        raise ValueError(d)
    p = 1
    while d % (10 * p) == 0:
        p *= 10
    if d >= 10 * p or counts.get(str(p), 0) < d // p:
        raise ValueError("d can't be taken from its place's count")
    return sum(int(u) * _whole(c) for u, c in counts.items()) - d


def _rate(first, later, steps):
    q, r = divmod(_whole(later) - _whole(first), _whole(steps))
    if r or steps <= 0:
        raise ValueError("not a whole number each step")
    return q


RULES = {
    "pattern_fill_by_more_by": {
        "result": {
            "words": "the missing terms of a pattern that changes by one amount each step, in order: the change per "
                     "step is the difference between two given terms divided by the number of steps between them, "
                     "and each missing term is a given term changed by that much for each step to it",
            "run": _fill,
        },
        "take": {
            "words": "a number written as counts of place-value units, with enough of the units of the amount each "
                     "term changes by: that amount taken from that place's count, the number that is left",
            "run": _take,
        },
        "rate": {
            "words": "how much the pattern changes each step, from two given terms and the number of steps from the "
                     "first to the later: the later less the first, divided by the number of steps",
            "run": _rate,
        },
    },
}
