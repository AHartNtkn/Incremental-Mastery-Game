"""Grade 4: measure_compare_unit_size's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written with its units, as the problems' givens write it
("410 km 3 m"); amounts that a step has written in one unit are numbers of it; amounts written in one larger and one
smaller unit are [count of the larger, count of the smaller], as the convert_to_mixed skill writes them. A
comparison is "<", "=" or ">", read as the first amount against the second.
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


def _sign(x, y):
    return "<" if x < y else ">" if x > y else "="


def _compare(a, b):
    if isinstance(a, str) and isinstance(b, str):
        (ka, x), (kb, y) = _amount(a), _amount(b)
        if ka != kb:
            raise ValueError("not amounts of one kind")
        return _sign(x, y)
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            raise ValueError("not written in the same units")
        return _sign([_val(v) for v in a], [_val(v) for v in b])
    if isinstance(a, list) or isinstance(b, list) or isinstance(a, str) or isinstance(b, str):
        raise ValueError("not written alike")
    return _sign(_val(a), _val(b))


def _single(s):
    (n, u), = _parts(s)
    k, size = _unit(u)
    return n, k, size


def _takes(a, b):
    """The counts are equal, or one amount is at most one of the other's unit and the other's count is at least 1."""
    (na, ka, ua), (nb, kb, ub) = _single(a), _single(b)
    if ka != kb:
        return False
    return na == nb or (na * ua <= ub and nb >= 1) or (nb * ub <= ua and na >= 1)


def _chain(rel, b):
    """rel: one of b's unit against the first amount."""
    (n, _), = _parts(b)
    if rel == "<" or n < 1:
        raise ValueError("nothing follows")
    return "=" if rel == "=" and n == 1 else "<"


RULES = {
    "measure_compare_unit_size": {
        "result": {
            "words": "the first amount against the second: <, = or >, found from how one of each unit compares, where "
                     "the two counts are equal or one amount is at most one of the other's unit",
            "run": _compare,
            "takes": _takes,
        },
        "chain": {
            "words": "how one of the second amount's unit compares with the first amount, and the second amount, a "
                     "count of that unit of at least 1: the first amount against the second, = where one of the unit "
                     "equals the first amount and the count is 1, < where one of the unit is greater than the first "
                     "amount or equals it and the count is more than 1",
            "run": _chain,
        },
        "same_count": {
            "words": "how one of the first amount's unit compares with one of the second's, the two amounts being the "
                     "same count of their units: the amounts compare the same way",
            "run": lambda rel: {"<": "<", "=": "=", ">": ">"}[rel],
        },
    },
}
