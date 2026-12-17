"""Grade 4: containers_needed's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A division's result is written [quotient, remainder].
"""

RULES = {
    "containers_needed": {
        "result": {
            "words": "the fewest containers that hold every item: the number of items (a times b) divided by what "
                     "one container holds, the items left over needing one more container",
            "run": lambda a, b, k: -(-(a * b) // k),
        },
        "extra": {
            "words": "how many more containers the items left over after the full ones need: 1 if any are left "
                     "over, 0 if none",
            "run": lambda q, r: 1 if r else 0,
        },
    },
}
