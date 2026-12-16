"""Grade 4: round_among's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers and place-value units are numbers (a unit by its value,
1000 for thousands); several numbers are a list.
"""


def _whole(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError(n)
    return n


def _round(n, u):
    return (2 * _whole(n) + _whole(u)) // (2 * u) * u


def _pick(ns, rounded, t):
    if len(ns) != len(rounded):
        raise ValueError((ns, rounded))
    return [n for n, r in zip(ns, rounded) if r == t]


RULES = {
    "round_among": {
        "result": {
            "words": "every one of the numbers whose multiple of the unit nearest it is the target (half-way rounds "
                     "up), each listed once, in any order",
            "run": lambda ns, u, t: _pick(ns, [_round(n, u) for n in ns], t),
            "same": lambda v: sorted(set(v)),
        },
        "select": {
            "words": "the numbers whose rounding equals the target",
            "run": _pick,
            "same": lambda v: sorted(set(v)),
        },
    },
}
