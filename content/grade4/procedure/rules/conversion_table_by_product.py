"""Grade 4: conversion_table_by_product's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: a unit is its name
as written ("ft"), an amount is the number of its unit. The rule that turns an amount in the larger unit into the
smaller is written as the number it multiplies by.
"""
from fractions import Fraction as _F

_FAMILIES = [
    {"mm": 1, "cm": 10, "m": 1000, "km": 1000000},
    {"in": 1, "ft": 12, "yd": 36, "mi": 63360},
    {"mg": 1, "g": 1000, "kg": 1000000},
    {"oz": 1, "lb": 16, "ton": 32000},
    {"mL": 1, "L": 1000},
    {"fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
    {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
    {"month": 1, "year": 12},
    {"cent": 1, "dollar": 100},
]
_NAMES = {
    "millimeter": "mm", "centimeter": "cm", "meter": "m", "kilometer": "km", "inch": "in", "inches": "in",
    "foot": "ft", "feet": "ft", "yard": "yd", "mile": "mi", "milligram": "mg", "gram": "g", "kilogram": "kg",
    "ounce": "oz", "pound": "lb", "milliliter": "mL", "liter": "L", "cup": "c", "pint": "pt", "quart": "qt",
    "gallon": "gal", "second": "s", "sec": "s", "minute": "min", "hour": "h", "hr": "h", "d": "day",
    "wk": "week", "yr": "year", "dollars": "dollar", "cents": "cent",
}


def _unit(u):
    """(family, size in the family's smallest unit) of a unit written as the problems write it."""
    for name in (u, u[:-1] if u.endswith("s") else None):
        if name is None:
            continue
        name = _NAMES.get(name, name)
        for i, fam in enumerate(_FAMILIES):
            if name in fam:
                return i, fam[name]
    raise ValueError(f"unknown unit {u!r}")


def _ratio(big, small):
    """How many of the unit small make one of the unit big (a units table: the facts of the base)."""
    (f1, s1), (f2, s2) = _unit(big), _unit(small)
    if f1 != f2:
        raise ValueError(f"{big} and {small} don't measure the same kind of thing")
    return _F(s1, s2)


def _table(big, small, counts):
    r = _ratio(big, small)
    if r <= 1 or r.denominator != 1:
        raise ValueError(f"{small} doesn't go a whole number of times into {big}")
    r = int(r)
    return [r] + [c * r for c in counts]


RULES = {
    "conversion_table_by_product": {
        "result": {
            "words": "given a larger unit big, a smaller unit small of the same kind and a list of amounts counts in "
                     "the larger unit: first the rule, written as the number to multiply by (how many of the smaller "
                     "make one of the larger), then each amount of counts in the smaller unit, in the order given",
            "run": _table,
        },
        "rule": {
            "words": "how many of the smaller unit make one of the larger: the rule that turns any amount in the "
                     "larger unit into the smaller, multiply by that number, written as that number",
            "run": lambda ratio: ratio,
        },
    },
}
