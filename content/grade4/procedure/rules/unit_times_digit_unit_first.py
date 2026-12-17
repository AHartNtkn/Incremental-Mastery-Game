"""Grade 4: unit_times_digit_unit_first's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A whole number is a JSON number; a count of one place-value unit is a
record keyed by the unit's value, {"100": 16} for 16 hundreds. The method regroups the product with factor_regroup so
k multiplies the unit first (times_ten), then takes c times that count of the unit with unit_times_digit's own method;
it has no steps of its own, so its only rule is its result.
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
    "unit_times_digit_unit_first": {
        "result": {
            "words": "k × c of a place-value unit: k times c, as a count of the same unit",
            "run": lambda a, b: _val(a) * _val(b),
            "same": _val,
        },
    },
}
