"""Grade 4: change_start's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. change_start has no steps of its own: its solutions use other skills
whole.
"""

RULES = {
    "change_start": {
        "result": {
            "words": "the start amount: the end amount less what it grew by",
            "run": lambda end, change: end - change,
        },
    },
}
