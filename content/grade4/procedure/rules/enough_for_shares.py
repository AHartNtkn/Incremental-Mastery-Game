"""Grade 4: enough_for_shares' step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written as the problems write it, its number then its
unit ("4 gal", "3 × 16 gal", "2 c"); an amount a step has put in one unit is the number of that unit; whether it is
enough is true or false. The method finds how many recipients the amount serves at what each needs and compares
that with the number of recipients.
"""
import re as _re
from fractions import Fraction as _F

_FAMILIES = [
    {"mm": 1, "cm": 10, "m": 1000, "km": 1000000},
    {"in": 1, "ft": 12, "yd": 36, "mi": 63360},
    {"mg": 1, "g": 1000, "kg": 1000000},
    {"oz": 1, "lb": 16, "ton": 32000},
    {"mL": 1, "L": 1000},
    {"fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
    {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
    {"cent": 1, "dollar": 100},
]
_NAMES = {
    "millimeter": "mm", "centimeter": "cm", "meter": "m", "kilometer": "km", "inch": "in", "inches": "in",
    "foot": "ft", "feet": "ft", "yard": "yd", "mile": "mi", "milligram": "mg", "gram": "g", "kilogram": "kg",
    "ounce": "oz", "pound": "lb", "milliliter": "mL", "liter": "L", "cup": "c", "pint": "pt", "quart": "qt",
    "gallon": "gal", "second": "s", "minute": "min", "hour": "h", "hr": "h", "cents": "cent", "dollars": "dollar",
}


def _unit(u):
    """(family, size in the family's smallest unit) of a unit as the problems write it."""
    for name in (u, u[:-1] if u.endswith("s") else None):
        if name is None:
            continue
        name = _NAMES.get(name, name)
        for i, fam in enumerate(_FAMILIES):
            if name in fam:
                return i, fam[name]
    raise ValueError(f"unknown unit {u!r}")


def _amount(a):
    """(family, size in the family's smallest unit) of an amount: a number, or numbers multiplied, then a unit."""
    m = _re.fullmatch(r"\s*([\d,]+(?:\s*[×x*]\s*[\d,]+)*)\s+([A-Za-z][A-Za-z ]*?)\s*", str(a))
    if not m:
        raise ValueError(f"not an amount: {a!r}")
    q = 1
    for f in _re.split(r"\s*[×x*]\s*", m[1]):
        q *= int(f.replace(",", ""))
    fam, size = _unit(m[2])
    return fam, q * size


def _enough(amount, n, each):
    (f1, have), (f2, one) = _amount(amount), _amount(each)
    if f1 != f2:
        raise ValueError(f"{amount} and {each} don't measure the same kind of thing")
    return have >= n * one


def _num(v):
    if isinstance(v, bool):
        raise ValueError(v)
    return _F(str(v).replace(",", "")) if isinstance(v, str) else _F(v)


RULES = {
    "enough_for_shares": {
        "result": {
            "words": "true if the amount is at least the number of recipients times what each needs, both in one "
                     "unit; false if it is less",
            "run": _enough,
        },
        "serves_enough": {
            "words": "with how many recipients the amount serves at what each needs, and the number of recipients: "
                     "true if it serves at least that many, false if fewer",
            "run": lambda serves, n: _num(serves) >= _num(n),
        },
    },
}
