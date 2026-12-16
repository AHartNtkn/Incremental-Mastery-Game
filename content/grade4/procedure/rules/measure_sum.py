"""Grade 4: measure_sum's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written with its units as the problems' givens write it
("1 km 431 m"); an amount whose unit a given fixes is a plain number of that unit.
"""
import re as _re
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind (the units table: facts of the base).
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
    """(kind, size in the kind's smallest unit) of a unit written as the problems write it."""
    for name in (u, u[:-1] if u.endswith("s") else None):
        if name is None:
            continue
        name = _NAMES.get(name, name)
        for i, fam in enumerate(_FAMILIES):
            if name in fam:
                return i, _F(fam[name])
    raise ValueError(f"unknown unit {u!r}")


def _val(v):
    """An exact number from a value: 12, "1,000", "3/4", "1 1/3" or "0.4"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if " " in s:
            w, f = s.split(" ")
            return int(w) + _F(f)
        return _F(s)
    raise ValueError(v)


_NUM = r"\d[\d,]*(?:\.\d+)?(?: \d+/\d+)?|\d+/\d+"


def _amount(a):
    """An amount written with its units ("3 ft 2 in", "2,170 mL", "1 1/2 lb") as (kind, size in the kind's smallest
    unit)."""
    if not isinstance(a, str):
        raise ValueError(a)
    parts = _re.findall(rf"({_NUM}) ([A-Za-z][A-Za-z]*(?: oz)?)", a.strip())
    if not parts or " ".join(f"{n} {u}" for n, u in parts) != " ".join(a.split()):
        raise ValueError(a)
    kinds = {_unit(u)[0] for _, u in parts}
    if len(kinds) != 1:
        raise ValueError(a)
    return kinds.pop(), sum(_val(n) * _unit(u)[1] for n, u in parts)


def _units_of(a):
    return [u for _, u in _re.findall(rf"({_NUM}) ([A-Za-z][A-Za-z]*(?: oz)?)", a)]


def _out(q):
    """An exact number as the problems write it: a whole number, else "n/d", else "w n/d"."""
    q = _F(q)
    if q.denominator == 1:
        return int(q)
    w, r = divmod(q.numerator, q.denominator)
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _total(xs, unit):
    kinds = set()
    total = 0
    for x in xs:
        k, size = _amount(x)
        kinds.add(k)
        total += size
    k, size = _unit(unit)
    if kinds != {k}:
        raise ValueError("not amounts of the unit's kind")
    return _out(total / size)


def _make_ten(a, b):
    """a split into what b needs to reach the next multiple of ten, and the rest."""
    a, b = _val(a), _val(b)
    need = -b % 10
    if a.denominator != 1 or b.denominator != 1 or need == 0 or need >= a:
        raise ValueError("no part of a to make b up to a ten")
    return [_out(need), _out(a - need)]


RULES = {
    "measure_sum": {
        "result": {
            "words": "the total of the amounts in the unit wanted: every amount's parts in one unit, added, and the "
                     "sum written as a number of the unit wanted",
            "run": _total,
            "same": lambda v: str(_val(v)),
        },
        "make_ten": {
            "words": "two counts of one unit to be added, a and b: a split into two parts, the count b needs to reach "
                     "the next multiple of ten and what is left of a (in either order)",
            "run": _make_ten,
            "same": lambda v: sorted(str(_val(x)) for x in v),
        },
    },
}
