"""Grade 4: difference's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Every step of difference's solutions is in the base or uses another skill whole (renaming a unit, subtracting
counts of one unit, writing a number from its unit counts), so the skill has no own steps: only its result.
"""

RULES = {
    "difference": {
        "result": {
            "words": "a minus b: how much greater the whole number a is than the whole number b (b at most a)",
            "run": lambda a, b: a - b,
        },
    },
}
