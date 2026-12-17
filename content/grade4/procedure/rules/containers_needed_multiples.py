"""Grade 4: containers_needed_multiples's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. An array is {"rows": ..., "per_row": ...}; a list of multiples is a
list of whole numbers.
"""

RULES = {
    "containers_needed_multiples": {
        "result": {
            "words": "the fewest containers that hold every item: the number of items (a times b) divided by what "
                     "one container holds, the items left over needing one more container",
            "run": lambda a, b, k: -(-(a * b) // k),
        },
        "array": {
            "words": "the product drawn as an array: a rows of b",
            "run": lambda a, b: {"rows": a, "per_row": b},
        },
        "first_enough": {
            "words": "how many containers the first multiple of a container's size that is at least the number of "
                     "items stands for: its place in the list of multiples counted from the container's size",
            "run": lambda n, multiples: next(i + 1 for i, m in enumerate(sorted(multiples)) if m >= n),
        },
    },
}
