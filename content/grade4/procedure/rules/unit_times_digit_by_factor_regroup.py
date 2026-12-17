"""Grade 4: unit_times_digit_by_factor_regroup's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A whole number is a JSON number; a count of one place-value unit is a
record keyed by the unit's value, {"100": 16} for 16 hundreds. The method regroups the product with factor_regroup so
the one-digit numbers multiply first, and multiplies their product by the unit with times_ten; it has no steps of its
own, so its only rule is its result.
"""


def _val(x):
    """The number a value is: a whole number, or counts of place-value units ({"100": 3} is 300)."""
    if isinstance(x, bool):
        raise ValueError(x)
    if isinstance(x, int):
        return x
    if isinstance(x, dict) and x:
        return sum(int(u) * c for u, c in x.items())
    raise ValueError(x)


RULES = {
    "unit_times_digit_by_factor_regroup": {
        "result": {
            "words": "k × c of a place-value unit, as a number: k times c, times the unit",
            "run": lambda a, b: _val(a) * _val(b),
            "same": _val,
        },
    },
}
