"""Grade 4: convert_to_mixed's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount in two units is written [count of the larger unit, count of
the smaller unit], in the units the problem names.
"""
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind, so that one unit's size over another's is how many of the
# second make one of the first. Plural spellings name the same unit.
_UNITS = {
    "length": {"mm": 1, "cm": 10, "m": 1000, "km": 1000000,
               "in": 1, "ft": 12, "yd": 36, "mi": 63360},
    "mass": {"g": 1, "kg": 1000, "oz": 1, "lb": 16},
    "capacity": {"mL": 1, "L": 1000, "fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
    "time": {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800, "year": 31536000},
    "money": {"cent": 1, "dollar": 100},
}
_SPELLINGS = {"sec": "s", "second": "s", "seconds": "s", "minute": "min", "minutes": "min", "mins": "min",
              "hr": "h", "hour": "h", "hours": "h", "hrs": "h", "days": "day", "weeks": "week", "years": "year",
              "inch": "in", "inches": "in", "foot": "ft", "feet": "ft", "yard": "yd", "yards": "yd",
              "mile": "mi", "miles": "mi", "pound": "lb", "pounds": "lb", "lbs": "lb", "ounce": "oz",
              "ounces": "oz", "cup": "c", "cups": "c", "pint": "pt", "pints": "pt", "quart": "qt",
              "quarts": "qt", "gallon": "gal", "gallons": "gal", "l": "L", "ml": "mL",
              "cents": "cent", "dollars": "dollar"}
# Metric and customary units of one kind don't convert into each other by a whole number; they are kept apart.
_SYSTEM = {"in": "c", "ft": "c", "yd": "c", "mi": "c", "oz": "c", "lb": "c", "fl oz": "c", "c": "c", "pt": "c",
           "qt": "c", "gal": "c"}


def _unit(name):
    """(kind, system, size) of a unit name."""
    u = _SPELLINGS.get(name.strip(), name.strip())
    for kind, sizes in _UNITS.items():
        if u in sizes:
            return kind, _SYSTEM.get(u, "m") if kind not in ("time", "money") else kind, sizes[u]
    raise ValueError(f"unknown unit {name!r}")


def _ratio(larger, smaller):
    """How many of the smaller unit make one of the larger."""
    k1, s1, a = _unit(larger)
    k2, s2, b = _unit(smaller)
    if (k1, s1) != (k2, s2):
        raise ValueError("units of different kinds")
    return _F(a, b)


def _whole_ratio(larger, smaller):
    r = _ratio(larger, smaller)
    if r.denominator != 1 or r <= 1:
        raise ValueError("not a larger unit made of a whole number of the smaller")
    return int(r)


def _split(q, ratio):
    if ratio < 2:
        raise ValueError("ratio")
    return [q - q % ratio, q % ratio]


def _rename(split, ratio):
    many, rest = split
    if many % ratio or not 0 <= rest < ratio:
        raise ValueError("not a split into whole larger units and a rest")
    return [many // ratio, rest]


RULES = {
    "convert_to_mixed": {
        "result": {
            "words": "the amount as [how many whole larger units it holds, what is left in the smaller unit], what "
                     "is left being less than one larger unit",
            "run": lambda q, unit, to: list(divmod(q, _whole_ratio(to, unit))),
        },
        "split": {
            "words": "the amount split into two parts, [the most whole groups of one larger unit it holds, written "
                     "in the smaller unit; what is left, less than one larger unit], from the amount and how many "
                     "of the smaller unit make one larger",
            "run": _split,
        },
        "rename": {
            "words": "the split amount with its whole groups renamed as larger units: [how many larger units, what "
                     "is left in the smaller unit]",
            "run": _rename,
        },
    },
}
