"""Grade 4: sum_then_times_each's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The method multiplies each of a and b by k and adds the two products.
Every step of its solutions is in the base or uses another skill whole (a multiple of a unit times a digit, a sum),
so it has no own steps: only its result.
"""

RULES = {
    "sum_then_times_each": {
        "result": {
            "words": "k times as much as a and b together: a times k and b times k, the two products added",
            "run": lambda a, b, k: k * a + k * b,
        },
    },
}
