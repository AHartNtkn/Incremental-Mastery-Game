"""Grade 4: two_kinds_from_parts's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Counts are whole numbers. A step that only sets up a division produces
the list of the two numbers the division works on, [dividend, divisor].
"""


def _result(T, p, k):
    if T % p:
        raise ValueError("the parts don't make whole items")
    items = T // p
    if items % (k + 1):
        raise ValueError("the items don't split into the two kinds")
    return items // (k + 1)


RULES = {
    "two_kinds_from_parts": {
        "result": {
            "words": "how many items of the fewer kind: the parts divided by the parts in one item give the items; the "
                     "items divided by one more than how many times as many the other kind is",
            "run": _result,
        },
        "units": {
            "words": "the items as equal units, the fewer kind one unit and the other kind as many units as it is "
                     "times as many: the items and the number of units together (one more than that times), to "
                     "divide",
            "run": lambda items, k: [items, k + 1],
        },
    },
}
