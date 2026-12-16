"""Grade 4: measure_order's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written with its units, as the problems' givens write it
("6 km 45 m"); an amount a step has written in one unit is the number of that unit, and one written in one larger
and one smaller unit is [count of the larger, count of the smaller], as the convert_to_mixed skill writes it. The
amounts in order are a list of them as the problem writes them.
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


def _out(q):
    """An exact number as the problems write it: a whole number, else a fraction "n/d"."""
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _num_same(v):
    return str(_val(v))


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


def _key(v):
    return [_val(x) for x in v] if isinstance(v, list) else _val(v)


def _in_order(result, xs, keys, order):
    if not isinstance(result, list) or sorted(result) != sorted(xs):
        return False
    pos, by = {}, {}
    for x, k in zip(xs, keys):
        by.setdefault(x, []).append(k)
    ks = []
    for r in result:
        ks.append(by[r][pos.get(r, 0)])
        pos[r] = pos.get(r, 0) + 1
    pairs = list(zip(ks, ks[1:]))
    if order == "ascending":
        return all(a <= b for a, b in pairs)
    if order == "descending":
        return all(a >= b for a, b in pairs)
    raise ValueError(f"not an order: {order!r}")


def _result(result, xs, order, unit=None):
    vals = [_amount(x) for x in xs]
    if len({k for k, _ in vals}) != 1:
        raise ValueError("not amounts of one kind")
    return _in_order(result, xs, [v for _, v in vals], order)


def _ascending(result, xs, values):
    if len(xs) != len(values):
        raise ValueError("an amount without its value")
    keys = [_key(v) for v in values]
    if len({type(k) for k in keys}) != 1:
        raise ValueError("values not written alike")
    return _in_order(result, xs, keys, "ascending")


def _as_given(result, xs, values, ordered):
    """Each value of the ordered list replaced by the amount, as the problem writes it, that has that value."""
    if len(xs) != len(values) or not isinstance(result, list) or len(result) != len(ordered):
        raise ValueError("an amount without its value")
    if sorted(result) != sorted(xs) or sorted(map(_key, ordered)) != sorted(map(_key, values)):
        return False
    left = list(zip(xs, map(_key, values)))
    for r, o in zip(result, ordered):
        if (r, _key(o)) not in left:
            return False
        left.remove((r, _key(o)))
    return True


RULES = {
    "measure_order": {
        "result": {
            "words": "every one of the amounts, as the problem writes it, each once, in the order asked for (least "
                     "first for ascending, greatest first for descending), by their sizes once all are written in one "
                     "unit; equal amounts in either order",
            "check": _result,
        },
        "join": {
            "words": "the two parts of an amount, the larger unit's part already written in the smaller unit: the "
                     "whole amount in the smaller unit, their sum",
            "run": lambda a, b: _out(_val(a) + _val(b)),
            "same": _num_same,
        },
        "ascending": {
            "words": "the amounts as the problem writes them, and each one's value written alike (numbers of one "
                     "unit, or counts of the same larger and smaller unit, compared larger unit first): the amounts "
                     "from least value to greatest, equal ones in either order",
            "check": _ascending,
        },
        "as_given": {
            "words": "the amounts as the problem writes them, each one's value, and those values in order: each value "
                     "in the order replaced by the amount it is the value of, as the problem writes it (amounts with "
                     "equal values in either order)",
            "check": _as_given,
        },
    },
}
