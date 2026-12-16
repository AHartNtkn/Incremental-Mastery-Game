"""Grade 4: closer_to's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. closer_to has no steps of its own: its solutions use other skills whole.
"""


def _closer(n, a, b):
    da, db = abs(n - a), abs(b - n)
    return a if da < db else b if db < da else "equal"


RULES = {
    "closer_to": {
        "result": {
            "words": "whichever of a and b is the smaller distance from n, or \"equal\" if they are equally far",
            "run": lambda n, a, b: _closer(n, a, b),
        },
    },
}
