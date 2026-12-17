"""Grade 4: unit_times_digit's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A whole number is a JSON number; a count of one place-value unit is a
record keyed by the unit's value, {"100": 6} for 6 hundreds. A count of a unit and the number it makes are the same
result: a step may write the count as a number at once, while writing it as a number after is another skill.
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


def _one_unit(x):
    """(unit, count) of a count of one place-value unit; a whole number is a count of ones."""
    if isinstance(x, bool):
        raise ValueError(x)
    if isinstance(x, int):
        return 1, x
    if isinstance(x, dict) and len(x) == 1:
        (u, c), = x.items()
        u = int(u)
        if u < 1 or str(u) != "1" + "0" * (len(str(u)) - 1) or isinstance(c, bool) or not isinstance(c, int):
            raise ValueError(x)
        return u, c
    raise ValueError(x)


def _times_unit(k, units):
    """k times a count of one place-value unit, as a count of that unit."""
    u, c = _one_unit(units)
    if isinstance(k, bool) or not isinstance(k, int):
        raise ValueError(k)
    return {str(u): k * c}


RULES = {
    "unit_times_digit": {
        "result": {
            "words": "k × c of a place-value unit: k times the count c, as a count of the same unit",
            "run": lambda a, b: _val(a) * _val(b),
            "same": _val,
        },
        "times_unit": {
            "words": "a one-digit number times a count of a place-value unit: the number times the count, as a count "
                     "of the same unit",
            "run": _times_unit,
            "same": _val,
        },
    },
}
