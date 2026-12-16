"""Grade 4: missing_factor_by_divide's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The known factor a, the product p and the unknown factor are whole
numbers; a quotient and remainder are [quotient, remainder], as divide writes them. Every step of the skill's
solutions uses another skill whole, so the skill has only its result.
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
    "missing_factor_by_divide": {
        "result": {
            "words": "the unknown factor: the product divided by the known factor, the quotient with remainder 0",
            "run": _factor,
            "same": lambda v: v[0] if isinstance(v, list) and len(v) == 2 and v[1] == 0 else v,
        },
    },
}
