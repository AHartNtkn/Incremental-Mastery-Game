"""Grade 4: measure_least's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written with its unit, as the problems' givens write it
("54 cm", "69/100 m", "0.8 m"); an amount a step has written in one unit is the number of that unit, a fraction
"54/100" where it is one.
"""
import re as _re
from fractions import Fraction as _F


def _val(v):
    """An exact number from a value as the problems write it: 12, "1,000", "4.50", "3/4" or "1 1/3"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, (int, _F)):
        return _F(v)
    if isinstance(v, float):
        return _F(str(v))
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if " " in s:
            w, f = s.split(" ")
            return int(w) + _F(f)
        return _F(s)
    raise ValueError(v)


_FAMILIES = [  # each unit's size in the smallest unit of its kind: the units table of the base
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


_PART = _re.compile(r"\s*(\d[\d,]*(?:\.\d+)?(?: \d+/\d+)?|\d+/\d+|\.\d+) ?(fl oz|[A-Za-z]+)\s*")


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


def _parts(s):
    """An amount written with units ("22 3/4 lb", "410 km 3 m") as [(number, unit), ...]."""
    if not isinstance(s, str):
        raise ValueError(s)
    out, i = [], 0
    while i < len(s):
        m = _PART.match(s, i)
        if not m:
            raise ValueError(f"not an amount: {s!r}")
        out.append((_val(m[1]), m[2]))
        i = m.end()
    if not out:
        raise ValueError(f"not an amount: {s!r}")
    return out


def _amount(s):
    """(kind, size in the kind's smallest unit) of an amount written with units."""
    kinds, total = set(), _F(0)
    for q, u in _parts(s):
        k, size = _unit(u)
        kinds.add(k)
        total += q * size
    if len(kinds) != 1:
        raise ValueError(f"{s!r} mixes kinds of amount")
    return kinds.pop(), total


def _least(xs):
    vals = [_amount(x) for x in xs]
    if len({k for k, _ in vals}) != 1:
        raise ValueError("not amounts of one kind")
    m = min(v for _, v in vals)
    return [x for x, (_, v) in zip(xs, vals) if v == m]


def _to_larger(x, to):
    (q, u), = _parts(x)
    (ku, su), (kt, st) = _unit(u), _unit(to)
    r = st / su
    if ku != kt or r.denominator != 1 or r <= 1 or q.denominator != 1:
        raise ValueError("not a whole number of a smaller unit of the same kind")
    return f"{q.numerator}/{r.numerator}"


def _decimal(x):
    s = x.strip().split(" ")[0].replace(",", "")
    if "." not in s:
        raise ValueError("not a decimal")
    w, f = s.split(".")
    d = 10 ** len(f)
    return f"{int(w or 0) * d + int(f)}/{d}"


def _least_of(xs, values):
    if len(xs) != len(values):
        raise ValueError("an amount without its value")
    vs = [_val(v) for v in values]
    m = min(vs)
    return [x for x, v in zip(xs, vs) if v == m]


def _one(found):
    if len(found) != 1:
        raise ValueError("no single least")
    return found[0]


RULES = {
    "measure_least": {
        "result": {
            "words": "the least of the amounts, as the problem writes it: the one that is least once all are written "
                     "in one unit",
            "run": lambda xs: _one(_least(xs)),
        },
        "to_larger": {
            "words": "a whole number of a smaller unit written as a fraction of a larger unit of the same kind: that "
                     "number over how many of the smaller unit make one of the larger",
            "run": _to_larger,
            "same": lambda v: str(_val(v)),
        },
        "decimal": {
            "words": "a decimal written as a fraction: its digits as the numerator, over 10 for one decimal place, "
                     "100 for two",
            "run": _decimal,
            "same": lambda v: str(_val(v)),
        },
        "least": {
            "words": "the amounts as the problem writes them, and each one's value in one unit: the amount whose "
                     "value is least",
            "run": lambda xs, values: _one(_least_of(xs, values)),
        },
    },
}
