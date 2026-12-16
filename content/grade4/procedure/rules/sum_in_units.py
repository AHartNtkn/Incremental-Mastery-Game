"""Grade 4: sum_in_units's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A count of place-value units is a record keyed by the unit's value,
{"100": 5, "10": 6}; the units the total is wanted in are named the way the problems name them ("hundreds",
"tens", "ones"). The skill's own step finds the value of one amount given as counts of units.
"""

_NAMES = {"ones": 1, "tens": 10, "hundreds": 100, "thousands": 1000, "ten thousands": 10000,
          "hundred thousands": 100000, "millions": 1000000}


def _value(amount):
    """The number an amount of counts of place-value units stands for."""
    if isinstance(amount, bool) or not isinstance(amount, dict):
        raise ValueError(amount)
    return sum(int(u) * c for u, c in amount.items())


def _unit(u):
    if isinstance(u, int) and not isinstance(u, bool):
        return u
    return _NAMES[str(u).strip().lower()]


def _in_units(n, units):
    """n as counts of the units, as many of each unit as fit, largest unit first; the smallest unit takes the rest."""
    us = sorted({_unit(u) for u in units}, reverse=True)
    if n % us[-1]:
        raise ValueError(f"{n} can't be written in these units")
    out = {}
    for u in us:
        out[str(u)], n = divmod(n, u)
    return out


def _same_counts(v):
    """Counts of 0 don't change the amount."""
    return {u: c for u, c in v.items() if c}


RULES = {
    "sum_in_units": {
        "result": {
            "words": "the amounts added, and the total written as counts of the units named: as many of the largest "
                     "unit as fit, then as many of the next, down to the smallest",
            "run": lambda amounts, units: _in_units(sum(_value(a) for a in amounts), units),
            "same": _same_counts,
        },
        "value": {
            "words": "an amount given as counts of place-value units, as one number: each count times its unit's "
                     "value, added",
            "run": _value,
        },
        "write": {
            "words": "a whole number written as counts of the units named: as many of the largest unit as fit, then "
                     "as many of the next, down to the smallest",
            "run": _in_units,
            "same": _same_counts,
        },
    },
}
