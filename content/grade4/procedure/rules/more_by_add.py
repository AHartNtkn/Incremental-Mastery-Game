"""Grade 4: more_by_add's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The method adds the two numbers whole (a step of sum), so it has no own
step rule.
"""

RULES = {
    "more_by_add": {
        "result": {
            "words": "the number that much larger than n: n and d added",
            "run": lambda n, d: n + d,
        },
    },
}
