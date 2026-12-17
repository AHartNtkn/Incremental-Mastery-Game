"""Grade 4: counts_units_in's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount as counts of place-value units is {place's value: count},
the place's value written as a number ("0.1" for tenths); a unit is named in words ("hundredths"). A count of a unit
is a whole number. How many of one unit an amount is, is a count of that unit, written as every count of one unit
is: a record {unit's value: count}, such as {"100": 36} for 36 hundreds. One place's count regrouped one whole at a
time may be written as a list of the parts, one record for each.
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


def _key(v):
    """A unit's value as a record key: "1000", "1", "0.1", "0.01"."""
    v = _F(v)
    if v.denominator == 1:
        return str(v.numerator)
    s = f"{float(v):.10f}".rstrip("0")
    if _F(s) != v:
        raise ValueError(f"{v} is not a place-value unit")
    return s


def _of(c, unit):
    return {_key(unit): c}


def _one(rec):
    """(unit's value, count) of a count of one unit."""
    if not isinstance(rec, dict) or len(rec) != 1:
        raise ValueError(rec)
    (u, c), = rec.items()
    return _place(u), c


def _in_units(counts, u):
    unit = _PLACES[u]
    return _of(_whole(sum(n * _place(p) for p, n in counts.items()) / unit), unit)


def _regroup(count, place, u):
    if _place(place) <= _PLACES[u]:
        raise ValueError("not a larger place")
    return _of(_whole(count * _place(place) / _PLACES[u]), _PLACES[u])


def _total(v):
    """A count of one unit, or its parts (all of one unit), as one count of the unit."""
    parts = v if isinstance(v, list) else [v]
    units = {_one(x)[0] for x in parts}
    if len(units) != 1:
        raise ValueError("not one unit")
    return _of(sum(_one(x)[1] for x in parts), units.pop())


def _per_unit(place, u):
    t = _place(place) / _PLACES[u]
    if t <= 1:
        raise ValueError("not a larger place")
    return _whole(t)


def _count(v):
    """A count of the unit, written as a record or as the bare number (the unit is the one the problem names)."""
    if isinstance(v, dict) and len(v) == 1:
        return next(iter(v.values()))
    return v


def _add(regrouped, count):
    r, c = _total(regrouped), _total(count)
    (ur, nr), = r.items()
    (uc, nc), = c.items()
    if _place(ur) != _place(uc):
        raise ValueError("not one unit")
    return _of(nr + nc, _place(ur))


RULES = {
    "counts_units_in": {
        "result": {
            "words": "how many of the smaller unit the amount is: each place's count times how many of the smaller "
                     "unit make one of that place, added",
            "run": _in_units,
            "same": _count,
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
                     "unit, as a count of that unit",
            "run": _add,
        },
        "per_unit": {
            "words": "how many of the smaller unit make one of a larger place (to be multiplied by that place's count)",
            "run": _per_unit,
        },
    },
}
