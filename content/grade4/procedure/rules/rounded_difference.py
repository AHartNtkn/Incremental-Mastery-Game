"""Grade 4: rounded_difference's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers and place-value units are numbers (a unit by its value,
10000 for ten thousands). Every step is a step of another skill, so the skill has only its result.
"""


def _round(n, u):
    if not all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in (n, u)) or u == 0:
        raise ValueError((n, u))
    return (2 * n + u) // (2 * u) * u


def _result(a, b, u):
    if a < b:
        raise ValueError((a, b))
    return _round(a, u) - _round(b, u)


RULES = {
    "rounded_difference": {
        "result": {
            "words": "a minus b, each first rounded to the nearest multiple of the unit (half-way rounds up)",
            "run": _result,
        },
    },
}
