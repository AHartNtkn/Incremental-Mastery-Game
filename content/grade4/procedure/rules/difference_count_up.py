"""Grade 4: difference_count_up's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. All of the skill's steps use other skills or the base, so it has only
its result.
"""

RULES = {
    "difference_count_up": {
        "result": {
            "words": "a − b: the sum of the jumps that count up from b to a",
            "run": lambda a, b: a - b,
        },
    },
}
