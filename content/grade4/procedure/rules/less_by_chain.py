"""Grade 4: less_by_chain's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written with its units, as the problems' givens write it
("5 m 20 cm"); the amounts each one is less than the last are a list.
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


def _fmt(q):
    """A number written as the problems write it, with thousands commas: "1,020", "3/4", "22 3/4"."""
    q = _F(q)
    w = q.numerator // q.denominator
    f = q - w
    if f == 0:
        return f"{w:,}"
    return f"{f.numerator}/{f.denominator}" if w == 0 else f"{w:,} {f.numerator}/{f.denominator}"


def _compound(total, units):
    """An amount, given in the smallest unit of its kind, written in the units named, largest first, each part a
    whole number but the last."""
    sized = sorted(((_unit(u)[1], u) for u in units), reverse=True)
    out, left = [], _F(total)
    for i, (size, u) in enumerate(sized):
        n = left / size if i == len(sized) - 1 else left // size
        left -= n * size
        if n or (i == len(sized) - 1 and not out):
            out.append(f"{_fmt(n)} {u}")
    return " ".join(out)


def _last(a, ds):
    k, total = _amount(a)
    units = {u for _, u in _parts(a)}
    for d in ds:
        kd, x = _amount(d)
        if kd != k or x > total:
            raise ValueError("not an amount less than the last")
        total -= x
        units |= {u for _, u in _parts(d)}
    return _compound(total, units)


def _rename(x):
    (n, big), (m, small) = _parts(x)
    r = _unit(big)[1] / _unit(small)[1]
    if _unit(big)[0] != _unit(small)[0] or r <= 1 or n < 1:
        raise ValueError("not a larger and a smaller unit of one kind")
    return f"{_fmt(n - 1)} {big} {_fmt(m + r)} {small}"


def _total_same(v):
    k, total = _amount(v)
    return [k, str(total)]


RULES = {
    "less_by_chain": {
        "result": {
            "words": "the last amount: the first amount less each of the amounts in turn, written in the units they "
                     "are written in (any way of writing that amount is the same result)",
            "run": _last,
            "same": _total_same,
        },
        "rename": {
            "words": "an amount in a larger and a smaller unit, with one of the larger unit renamed as the smaller: "
                     "one fewer of the larger unit, and as many more of the smaller as make one of the larger",
            "run": _rename,
            "same": lambda v: [[str(n), u] for n, u in _parts(v)],
        },
    },
}
