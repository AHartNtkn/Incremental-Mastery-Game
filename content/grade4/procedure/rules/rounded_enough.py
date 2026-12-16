"""Grade 4: rounded_enough's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers and place-value units are numbers (a unit by its value,
100 for hundreds); a comparison is "<", "=" or ">", read as the first thing compared against the second. Every step
is a step of another skill, so the skill has only its result.
"""


def _round(n, u):
    if not all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in (n, u)) or u == 0:
        raise ValueError((n, u))
    return (2 * n + u) // (2 * u) * u


def _result(n, u):
    r = _round(n, u)
    if r < n:
        return ["<", n - r]
    return "=" if r == n else ">"


RULES = {
    "rounded_enough": {
        "result": {
            "words": "the number rounded to the nearest multiple of the unit (half-way rounds up), compared against "
                     "the number; where it is less, also how much less: the number minus its rounding",
            "run": _result,
        },
    },
}
