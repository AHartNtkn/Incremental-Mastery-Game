"""Grade 4: sum_then_times's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Every step of sum_then_times's solutions is in the base or uses another skill whole (a sum, a product, a multiple
of a unit times a digit), so the skill has no own steps: only its result.
"""

RULES = {
    "sum_then_times": {
        "result": {
            "words": "k times as much as a and b together: a and b added, and the sum multiplied by k",
            "run": lambda a, b, k: k * (a + b),
        },
    },
}
