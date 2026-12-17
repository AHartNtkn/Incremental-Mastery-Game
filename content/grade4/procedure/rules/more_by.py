"""Grade 4: more_by's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number is a whole number; a count of place-value units is a record
keyed by the unit's value ({"100000": 3}), and stands for the number it makes. The method adds the amount at its one
place, so it takes only an amount with one nonzero digit; its steps are all other skills' (unit_add_sub,
compose_units, from_unit_counts), so it has no own step rule.
"""


def _number(v):
    """A whole number, or a record of place-value counts, as the number it makes."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v
    if isinstance(v, dict):
        return sum(int(u) * c for u, c in v.items())
    raise ValueError(v)


def _one_place(n, d):
    """d is a whole number with exactly one nonzero digit."""
    if type(d) is not int or d <= 0:
        return False
    while d % 10 == 0:
        d //= 10
    return d < 10


RULES = {
    "more_by": {
        "result": {
            "words": "the number that much larger than n: n and d added",
            "run": lambda n, d: n + d,
            "same": _number,
            "takes": _one_place,
        },
    },
}
