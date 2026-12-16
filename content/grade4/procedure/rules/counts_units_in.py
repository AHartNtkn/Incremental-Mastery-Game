"""Grade 4: counts_units_in's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount as counts of place-value units is {place's value: count},
the place's value written as a number ("0.1" for tenths); a unit is named in words ("hundredths"). A count of a unit
is a whole number; one place's count regrouped one whole at a time may be written as a list of the parts, one for
each.
"""
from fractions import Fraction as _F

_PLACES = {"hundred thousands": 100000, "ten thousands": 10000, "thousands": 1000, "hundreds": 100, "tens": 10,
           "ones": 1, "tenths": _F(1, 10), "hundredths": _F(1, 100), "thousandths": _F(1, 1000)}


def _place(p):
    return _F(str(p))


def _whole(q):
    if q.denominator != 1:
        raise ValueError("not a whole count of the unit")
    return int(q)


def _in_units(counts, u):
    unit = _PLACES[u]
    return _whole(sum(n * _place(p) for p, n in counts.items()) / unit)


def _regroup(count, place, u):
    if _place(place) <= _PLACES[u]:
        raise ValueError("not a larger place")
    return _whole(count * _place(place) / _PLACES[u])


def _total(v):
    return sum(v) if isinstance(v, list) else v


RULES = {
    "counts_units_in": {
        "result": {
            "words": "how many of the smaller unit the amount is: each place's count times how many of the smaller "
                     "unit make one of that place, added",
            "run": _in_units,
        },
        "regroup": {
            "words": "one larger place's count as a count of the smaller unit: the count times how many of the "
                     "smaller unit make one of that place (written as one number, or as one part for each of the "
                     "place's units)",
            "run": _regroup,
            "same": _total,
        },
        "add": {
            "words": "the regrouped count (or its parts) added to the count the amount already has of the smaller "
                     "unit",
            "run": lambda regrouped, count: _total(regrouped) + count,
        },
    },
}
