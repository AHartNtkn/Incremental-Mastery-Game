"""Grade 4: counts_units_in_by_times_ten's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. An amount as counts of place-value units is {place's value: count},
the place's value written as a number ("0.1" for tenths); a unit is named in words ("hundredths").
"""
from fractions import Fraction as _F

_PLACES = {"hundred thousands": 100000, "ten thousands": 10000, "thousands": 1000, "hundreds": 100, "tens": 10,
           "ones": 1, "tenths": _F(1, 10), "hundredths": _F(1, 100), "thousandths": _F(1, 1000)}


def _whole(q):
    if q.denominator != 1:
        raise ValueError("not a whole count of the unit")
    return int(q)


def _times(place, u):
    t = _F(str(place)) / _PLACES[u]
    if t <= 1:
        raise ValueError("not a larger place")
    return _whole(t)


RULES = {
    "counts_units_in_by_times_ten": {
        "result": {
            "words": "how many of the smaller unit the amount is: each place's count times how many of the smaller "
                     "unit make one of that place, added",
            "run": lambda counts, u: _whole(sum(n * _F(str(p)) for p, n in counts.items()) / _PLACES[u]),
        },
        "times": {
            "words": "how many times as many of the smaller unit as of the larger place make the same amount: how "
                     "many of the smaller unit make one of that place",
            "run": _times,
        },
    },
}
