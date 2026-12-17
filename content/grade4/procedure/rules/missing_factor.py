"""Grade 4: missing_factor's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The known factor a, the product p and the unknown factor are whole
numbers.
"""


def _whole(v):
    if isinstance(v, bool):
        raise ValueError(v)
    return int(v.replace(",", "")) if isinstance(v, str) else int(v)


def _factor(a, p):
    a, p = _whole(a), _whole(p)
    if a == 0 or p % a:
        raise ValueError("p isn't a whole number of times a")
    return p // a


RULES = {
    "missing_factor": {
        "result": {
            "words": "the unknown factor: the product divided by the known factor (a quotient written with its "
                     "remainder 0 counts as that quotient)",
            "run": _factor,
            "same": lambda v: v[0] if isinstance(v, list) and len(v) == 2 and v[1] == 0 else v,
        },
        "divide": {
            "words": "the known factor and the product: the product divided by the known factor, the number that "
                     "times the known factor makes the product",
            "run": _factor,
        },
    },
}
