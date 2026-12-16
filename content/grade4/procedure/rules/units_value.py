"""Grade 4: units_value's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A place-value unit is given as its value (1000 for thousands); a count
of one unit is a record keyed by the unit's value, {"1000": 24}.
"""


def _unit(u):
    u = int(u)
    if u < 10 or str(u).strip("0") != "1":
        raise ValueError("not a place-value unit of ten or more")
    return u


def _count(k):
    if isinstance(k, dict) and len(k) == 1:
        k = list(k.values())[0]
    if isinstance(k, bool) or not isinstance(k, int) or k < 0:
        raise ValueError(k)
    return k


def _value(k, u):
    return _count(k) * _unit(u)


def _split(k, u):
    """The count split into its tens and its ones, each still a count of the unit."""
    k, u = _count(k), _unit(u)
    return [{str(u): k - k % 10}, {str(u): k % 10}]


RULES = {
    "units_value": {
        "result": {
            "words": "what that many of the unit is worth: the count times the unit's value",
            "run": _value,
        },
        "split": {
            "words": "the count of the unit split into its tens and its ones (what is left after the tens), each "
                     "still a count of the same unit",
            "run": _split,
        },
    },
}
