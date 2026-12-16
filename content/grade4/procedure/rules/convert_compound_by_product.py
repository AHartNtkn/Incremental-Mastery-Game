"""Grade 4: convert_compound_by_product's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. An amount in two units is text as written ("13 qt 1 pt"); the amount
in one unit is a number, in the unit the problem names.
"""
import re
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind, so that one unit's size over another's is how many of the
# second make one of the first. Plural spellings name the same unit.
_UNITS = {
    "length": {"mm": 1, "cm": 10, "m": 1000, "km": 1000000,
               "in": 1, "ft": 12, "yd": 36, "mi": 63360},
    "mass": {"g": 1, "kg": 1000, "oz": 1, "lb": 16},
    "capacity": {"mL": 1, "L": 1000, "fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
    "time": {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800, "year": 31536000},
}
_SPELLINGS = {"sec": "s", "second": "s", "seconds": "s", "minute": "min", "minutes": "min", "mins": "min",
              "hr": "h", "hour": "h", "hours": "h", "hrs": "h", "days": "day", "weeks": "week", "years": "year",
              "inch": "in", "inches": "in", "foot": "ft", "feet": "ft", "yard": "yd", "yards": "yd",
              "mile": "mi", "miles": "mi", "pound": "lb", "pounds": "lb", "lbs": "lb", "ounce": "oz",
              "ounces": "oz", "cup": "c", "cups": "c", "pint": "pt", "pints": "pt", "quart": "qt",
              "quarts": "qt", "gallon": "gal", "gallons": "gal", "l": "L", "ml": "mL"}
# Metric and customary units of one kind don't convert into each other by a whole number; they are kept apart.
_SYSTEM = {"in": "c", "ft": "c", "yd": "c", "mi": "c", "oz": "c", "lb": "c", "fl oz": "c", "c": "c", "pt": "c",
           "qt": "c", "gal": "c"}


def _unit(name):
    """(kind, system, size) of a unit name."""
    u = _SPELLINGS.get(name.strip(), name.strip())
    for kind, sizes in _UNITS.items():
        if u in sizes:
            return kind, _SYSTEM.get(u, "m") if kind != "time" else "t", sizes[u]
    raise ValueError(f"unknown unit {name!r}")


def _ratio(larger, smaller):
    """How many of the smaller unit make one of the larger."""
    k1, s1, a = _unit(larger)
    k2, s2, b = _unit(smaller)
    if (k1, s1) != (k2, s2):
        raise ValueError("units of different kinds")
    return _F(a, b)


def _parts(q):
    """[(count, unit)] of an amount written in units, such as "4 week 3 day"."""
    ps = re.findall(r"(\d[\d,]*)\s*(fl oz|[A-Za-z]+)", q)
    if not ps:
        raise ValueError(f"no amount in {q!r}")
    return [(int(n.replace(",", "")), u) for n, u in ps]


def _num(q):
    return int(q) if q.denominator == 1 else str(q)


def _in(q, to):
    """The amount q (two units) in the unit to."""
    return _num(sum(n * _ratio(u, to) for n, u in _parts(q)))


def _factors(q, ratio):
    """The larger unit's count in q, and how many of the smaller unit make one of it."""
    return [_parts(q)[0][0], ratio]


RULES = {
    "convert_compound_by_product": {
        "result": {
            "words": "the amount in the unit asked for: the larger unit's count times how many of that unit make "
                     "one of the larger, plus the smaller unit's count",
            "run": lambda q, to: _in(q, to),
        },
        "factors": {
            "words": "the multiplication that turns the larger unit's count into the smaller unit: the larger unit's "
                     "count and how many of the smaller unit make one of the larger, as two factors in either order",
            "run": _factors,
            "same": sorted,
        },
    },
}
