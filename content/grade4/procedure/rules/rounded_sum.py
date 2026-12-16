"""Grade 4: rounded_sum's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers and place-value units are numbers (a unit by its value,
1000 for thousands); several numbers are a list. Every step is a step of another skill, so the skill has only its
result.
"""


def _round(n, u):
    if not all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in (n, u)) or u == 0:
        raise ValueError((n, u))
    return (2 * n + u) // (2 * u) * u


RULES = {
    "rounded_sum": {
        "result": {
            "words": "the sum of the numbers, each first rounded to the nearest multiple of the unit (half-way rounds "
                     "up)",
            "run": lambda ns, u: sum(_round(n, u) for n in ns),
        },
    },
}
