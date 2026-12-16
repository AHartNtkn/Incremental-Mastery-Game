"""Grade 4: to_whole_larger_unit's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The amount is written in a larger and a smaller unit, larger first, as
the problems' givens write it ("2 gal 3 qt"); the answer is a plain number in the unit the problem names (the given
fixes its unit); a step's amount in one unit is written with it ("1 qt").
"""
import re
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind.
_UNITS = {
    "length": {"mm": 1, "cm": 10, "m": 1000, "km": 1000000, "in": 1, "ft": 12, "yd": 36, "mi": 63360},
    "mass": {"g": 1, "kg": 1000, "oz": 1, "lb": 16},
    "capacity": {"mL": 1, "L": 1000, "fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
    "time": {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
}
_CUSTOMARY = {"in", "ft", "yd", "mi", "oz", "lb", "fl oz", "c", "pt", "qt", "gal"}


def _size(u):
    for kind, sizes in _UNITS.items():
        if u in sizes:
            return kind, u in _CUSTOMARY, sizes[u]
    raise ValueError(f"unknown unit {u!r}")


def _ratio(a, b):
    """How many of unit b make one of unit a."""
    ka, ca, sa = _size(a)
    kb, cb, sb = _size(b)
    if (ka, ca) != (kb, cb):
        raise ValueError("units of different kinds")
    return _F(sa, sb)


def _parts(q):
    """[(count, unit), (count, unit)] of an amount in a larger and a smaller unit."""
    ps = re.findall(r"(\d[\d,]*)\s*([A-Za-z][A-Za-z ]*?)(?=\s+\d|$)", str(q).strip())
    if len(ps) != 2:
        raise ValueError(q)
    (a, ua), (b, ub) = ps
    if _ratio(ua, ub) <= 1:
        raise ValueError("the larger unit first")
    return (int(a.replace(",", "")), ua), (int(b.replace(",", "")), ub)


def _missing_small(q):
    """(count, unit) of the least amount of the smaller unit that makes the amount a whole number of the larger."""
    (_, ua), (b, ub) = _parts(q)
    r = _ratio(ua, ub)
    if r.denominator != 1:
        raise ValueError("not a whole number of the smaller unit")
    return (-b) % int(r), ub


def _num(q):
    return int(q) if q.denominator == 1 else q


def _result(q, unit):
    n, ub = _missing_small(q)
    return _num(n * _ratio(ub, unit))


def _fill(q):
    n, ub = _missing_small(q)
    return f"{n} {ub}"


RULES = {
    "to_whole_larger_unit": {
        "result": {
            "words": "the least amount that, added, makes the amount a whole number of its larger unit, in the unit "
                     "named: what the smaller part lacks of one larger unit (nothing where it is already whole), "
                     "converted to the unit named",
            "run": _result,
        },
        "fill": {
            "words": "the least amount of the smaller unit that tops the smaller part up to one more of the larger "
                     "unit: how many of the smaller make one larger, less the smaller part (nothing where it is "
                     "already whole)",
            "run": _fill,
        },
    },
}
