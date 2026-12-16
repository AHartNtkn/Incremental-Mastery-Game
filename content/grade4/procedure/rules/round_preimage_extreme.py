"""Grade 4: round_preimage_extreme's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers and place-value units are numbers (a unit by its value,
1000 for thousands); two multiples or two half-way numbers are [lower, upper]; which end is wanted is "greatest" or
"least".
"""


def _whole(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError(n)
    return n


def _target(t, u):
    if _whole(u) < 2 or u % 2 or _whole(t) % u:
        raise ValueError((t, u))
    return t


def _result(t, u, which):
    _target(t, u)
    return {"greatest": t + u // 2 - 1, "least": max(t - u // 2, 0)}[which]


def _halfway(bounds):
    lo, hi = bounds
    if (lo + hi) % 2:
        raise ValueError(bounds)
    return (lo + hi) // 2


def _extreme(low, high, which):
    if not low < high:
        raise ValueError((low, high))
    return {"greatest": high - 1, "least": max(low, 0)}[which]


RULES = {
    "round_preimage_extreme": {
        "result": {
            "words": "the greatest (or least) whole number that rounds to the multiple at that unit, half-way numbers "
                     "rounding up: half a unit more than it, less one (or half a unit less than it, and no less than "
                     "0)",
            "run": _result,
        },
        "neighbours": {
            "words": "the multiples of the unit next to the given multiple: one unit less and one unit more",
            "run": lambda t, u: [_target(t, u) - u, t + u],
        },
        "halfway": {
            "words": "the number half-way between two multiples",
            "run": _halfway,
        },
        "extreme": {
            "words": "of the whole numbers from the lower half-way number (which rounds up into the range) to just "
                     "below the upper one (which rounds up out of it), the greatest: one less than the upper half-way "
                     "number; or the least: the lower half-way number (no less than 0)",
            "run": _extreme,
        },
    },
}
