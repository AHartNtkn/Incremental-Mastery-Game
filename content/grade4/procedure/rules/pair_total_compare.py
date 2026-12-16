"""Grade 4: pair_total_compare's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Every step of pair_total_compare's solutions uses another skill whole (subtracting whole numbers), so the skill has
no own steps: only its result. Its value is the size of the difference; whether the other amount is more or fewer
than a is not a value any step produces, but the way round the last subtraction is done.
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ValueError(v)
    return v


def _compare(t, a):
    if _whole(a) > _whole(t):
        raise ValueError("one amount is more than the total")
    return abs((t - a) - a)


RULES = {
    "pair_total_compare": {
        "result": {
            "words": "how much more or fewer the other amount is than a: the other amount is the total less a, and "
                     "the answer is the greater of the two less the smaller",
            "run": _compare,
        },
    },
}
