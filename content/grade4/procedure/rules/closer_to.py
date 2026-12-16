"""Grade 4: closer_to's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Its own step picks the nearer number once the two distances are
compared; a comparison is "<", "=" or ">", read x's distance against y's.
"""


def _closer(n, a, b):
    da, db = abs(n - a), abs(b - n)
    return a if da < db else b if db < da else "equal"


def _nearer(compare, x, y):
    return {"<": x, ">": y, "=": "equal"}[compare]


RULES = {
    "closer_to": {
        "result": {
            "words": "whichever of a and b is the smaller distance from n, or \"equal\" if they are equally far",
            "run": lambda n, a, b: _closer(n, a, b),
        },
        "nearer": {
            "words": "x and y, and their distances from n compared: the one whose distance is smaller, or \"equal\" "
                     "if the distances are equal",
            "run": _nearer,
        },
    },
}
