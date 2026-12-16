"""Grade 4: round_by_difference's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers and place-value units are numbers (a unit by its value,
100 for hundreds); the two multiples of the unit next to a number are [lower, upper].
"""


def _whole(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError(n)
    return n


RULES = {
    "round_by_difference": {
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
    },
}
