"""Grade 4: times_as_many_difference's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers; a count of units of the amount is a number.
"""

RULES = {
    "times_as_many_difference": {
        "result": {
            "words": "how much more k2 times the amount is than k1 times it: k2 − k1 times the amount",
            "run": lambda a, k1, k2: (k2 - k1) * a,
        },
        "units": {
            "words": "k2 units less k1 units of the same size: the number of units more, k2 − k1",
            "run": lambda k1, k2: k2 - k1,
        },
        "value": {
            "words": "a number of units, each the amount: what they make, the number times the amount",
            "run": lambda n, a: n * a,
        },
    },
}
