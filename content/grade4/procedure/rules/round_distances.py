"""Grade 4: round_distances's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers and place-value units are numbers (a unit by its value,
100 for hundreds); the two multiples of the unit next to a number are [lower, upper]; the distances from the number
down to the lower multiple and up to the upper one are found by the difference skill.
"""


def _whole(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError(n)
    return n


def _closer(bounds, below, above):
    lo, hi = bounds
    if _whole(below) + _whole(above) != hi - lo:
        raise ValueError((bounds, below, above))
    return lo if below < above else hi


RULES = {
    "round_distances": {
        "result": {
            "words": "the multiple of the unit nearest the number; a number exactly half-way between two multiples "
                     "rounds to the larger",
            "run": lambda n, u: (2 * _whole(n) + _whole(u)) // (2 * u) * u,
        },
        "bracket": {
            "words": "the two multiples of the unit next to the number: the greatest multiple not more than it, and "
                     "one unit more",
            "run": lambda n, u: [_whole(n) // _whole(u) * u, n // u * u + u],
        },
        "closer": {
            "words": "of the two multiples, the lower one if the number's distance down to it is less than its "
                     "distance up to the upper one, else the upper one",
            "run": _closer,
        },
    },
}
