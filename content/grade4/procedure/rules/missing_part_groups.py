"""Grade 4: missing_part_groups's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The total t, the number of equal parts k, their size x and the other
known parts (a list) are whole numbers. Every step of the skill's solutions uses another skill whole, so the skill has
only its result.
"""


def _whole(v):
    if isinstance(v, bool):
        raise ValueError(v)
    return int(v.replace(",", "")) if isinstance(v, str) else int(v)


def _unknown(t, k, x, other):
    left = _whole(t) - _whole(k) * _whole(x) - sum(_whole(o) for o in other)
    if left < 0:
        raise ValueError("the known parts are more than the total")
    return left


RULES = {
    "missing_part_groups": {
        "result": {
            "words": "the one unknown part: the total minus the k equal parts of size x (k times x) and minus the "
                     "other known parts",
            "run": _unknown,
        },
    },
}
