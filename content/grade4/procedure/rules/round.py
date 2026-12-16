"""Grade 4: round's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers and place-value units are numbers (a unit by its value,
1000 for thousands); the two multiples of the unit next to a number are [lower, upper]; a count of one place-value
unit is a record keyed by the unit's value, {"1000": 801, "100": 5}.
"""


def _whole(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError(n)
    return n


def _round(n, u):
    """The multiple of u nearest n, half-way rounding up."""
    n, u = _whole(n), _whole(u)
    return (2 * n + u) // (2 * u) * u


def _bracket(n, u):
    lo = _whole(n) // _whole(u) * u
    return [lo, lo + u]


def _halfway(bounds):
    lo, hi = bounds
    if (lo + hi) % 2:
        raise ValueError(bounds)
    return (lo + hi) // 2


def _nearer(n, bounds, halfway):
    lo, hi = bounds
    if not lo <= n <= hi or halfway != _halfway(bounds):
        raise ValueError((n, bounds, halfway))
    return hi if n >= halfway else lo


def _split(n, u):
    if _whole(u) < 10 or u % 10:
        raise ValueError(u)
    return {str(u): _whole(n) // u, str(u // 10): n // (u // 10) % 10}


def _digit_round(counts):
    (big, c), (small, digit) = sorted(((int(k), v) for k, v in counts.items()), reverse=True)
    if big != 10 * small or not 0 <= digit <= 9:
        raise ValueError(counts)
    return (c + (1 if digit >= 5 else 0)) * big


RULES = {
    "round": {
        "result": {
            "words": "the multiple of the unit nearest the number; a number exactly half-way between two multiples "
                     "rounds to the larger",
            "run": _round,
        },
        "bracket": {
            "words": "the two multiples of the unit next to the number: the greatest multiple not more than it, and "
                     "one unit more",
            "run": _bracket,
        },
        "halfway": {
            "words": "the number half-way between the two multiples",
            "run": _halfway,
        },
        "nearer": {
            "words": "of the two multiples, the upper one if the number is at least the half-way number, else the "
                     "lower one",
            "run": _nearer,
        },
        "split": {
            "words": "the count of the unit in the number (how many whole units it holds) and the digit in the next "
                     "smaller place",
            "run": _split,
        },
        "digit_round": {
            "words": "the count of the unit, one more if the next smaller place's digit is 5 or more, times the unit",
            "run": _digit_round,
        },
    },
}
