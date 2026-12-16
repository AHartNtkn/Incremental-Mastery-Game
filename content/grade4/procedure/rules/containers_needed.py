"""Grade 4: containers_needed's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A division's result is written [quotient, remainder]; an array
{"rows": ..., "per_row": ...}.
"""

RULES = {
    "containers_needed": {
        "result": {
            "words": "the fewest containers that hold every item: the number of items (a times b) divided by what "
                     "one container holds, the items left over needing one more container",
            "run": lambda a, b, k: -(-(a * b) // k),
        },
        "array": {
            "words": "the product drawn as an array: a rows of b",
            "run": lambda a, b: {"rows": a, "per_row": b},
        },
        "extra": {
            "words": "how many more containers the items left over after the full ones need: 1 if any are left "
                     "over, 0 if none",
            "run": lambda q, r: 1 if r else 0,
        },
        "first_enough": {
            "words": "how many containers the first multiple of a container's size that is at least the number of "
                     "items stands for: its place in the list of multiples counted from the container's size",
            "run": lambda n, multiples: next(i + 1 for i, m in enumerate(sorted(multiples)) if m >= n),
        },
    },
}
