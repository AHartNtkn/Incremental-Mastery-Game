"""Grade 4: more_by_split's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The method splits n at a place, adds d to the lower part and adds the
parts back together (steps of sum); the split is its own step.
"""


def _split(result, n):
    """result is [a, b] with a + b = n, a a whole number of some place's units and b less than one of that unit."""
    if not (isinstance(result, list) and len(result) == 2 and all(type(x) is int and x >= 0 for x in result)):
        return False
    a, b = result
    if a + b != n or a == 0:
        return False
    u = 10
    while u <= a:
        if a % u == 0 and b < u:
            return True
        u *= 10
    return False


RULES = {
    "more_by_split": {
        "result": {
            "words": "the number that much larger than n: n and d added",
            "run": lambda n, d: n + d,
        },
        "split": {
            "words": "the number split in two at one of its places: the part that is a whole number of that place's "
                     "units, and the rest, less than one of those units",
            "check": _split,
        },
    },
}
