"""Grade 4: units_in's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A place-value unit is given as its value (100 for hundreds); a count of
one unit is a record keyed by the unit's value, {"100": 53}.
"""


def _unit(u):
    u = int(u)
    if u < 10 or str(u).strip("0") != "1":
        raise ValueError("not a place-value unit of ten or more")
    return u


def _count_in(n, u):
    """How many of the unit u are in the whole number n (whole units only: what is left below u isn't counted)."""
    u = _unit(u)
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError(n)
    return {str(u): n // u}


def _regroup(n, u):
    """A digit's value at a place above u, as a count of u."""
    u = _unit(u)
    if n % u or n < u:
        raise ValueError("not a value at a place of u or above")
    p = 1
    while p * 10 <= n:
        p *= 10
    if n % p:
        raise ValueError("not one digit's value")
    return {str(u): n // u}


def _same(v):
    """A count of the unit, as a record {unit: count} or the bare count."""
    if isinstance(v, dict) and len(v) == 1:
        return list(v.values())[0]
    return v


RULES = {
    "units_in": {
        "result": {
            "words": "how many whole ones of the unit the number holds: its value divided by the unit's value, what "
                     "is left below one unit not counted",
            "run": _count_in,
            "same": _same,
        },
        "regroup": {
            "words": "one digit's value at a place larger than the unit, as a count of the unit: the digit times how "
                     "many of the unit one of that place makes",
            "run": _regroup,
            "same": _same,
        },
    },
}
