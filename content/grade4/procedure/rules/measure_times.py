"""Grade 4: measure_times's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written with its units as the problems' givens write it
("24 oz", "1 lb 8 oz", "1 1/2 lb"); a unit alone is its name ("yd"). How many times is a number.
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


def _times(a, b):
    (ka, x), (kb, y) = _amount(a), _amount(b)
    if ka != kb:
        raise ValueError("not amounts of one kind")
    return _out(x / y)


def _next_up(u):
    """The next larger unit of u's kind."""
    k, size = _unit(u)
    bigger = sorted((s, n) for n, s in _FAMILIES[k].items() if s > size)
    if not bigger:
        raise ValueError(f"no unit larger than {u}")
    return bigger[0][1], _F(bigger[0][0]) / size


def _split(q):
    """An amount in one unit as [the most of it that makes whole ones of the next larger unit, the rest]."""
    (n, u), = _re.findall(rf"({_NUM}) ([A-Za-z]+)", q)
    n = _val(n)
    _, ratio = _next_up(u)
    whole = (n // ratio) * ratio
    if whole == 0 or whole == n:
        raise ValueError("not more than one larger unit and a part")
    return [_out(whole), _out(n - whole)]


def _as_larger(q):
    """An amount written in its largest unit alone."""
    k, size = _amount(q)
    big = _units_of(q)[0]
    return f"{_out(size / _unit(big)[1])} {_NAMES.get(big, big)}"


def _unit_ratio(a, b):
    """Two units of one kind: how many of the smaller make one of the larger."""
    (ka, x), (kb, y) = _unit(a), _unit(b)
    if ka != kb:
        raise ValueError("not units of one kind")
    return _out(max(x, y) / min(x, y))


RULES = {
    "measure_times": {
        "result": {
            "words": "how many times the second amount the first is: both written in one unit, the first divided by "
                     "the second",
            "run": _times,
            "same": lambda v: str(_val(v)),
        },
        "split": {
            "words": "an amount in a smaller unit: two parts in that unit, the most of it that makes a whole number "
                     "of the next larger unit, and the rest, in that order",
            "run": _split,
        },
        "as_larger": {
            "words": "an amount in a larger and a smaller unit: the same amount in the larger unit alone, the smaller "
                     "part written as a fraction of one larger unit (a mixed number)",
            "run": _as_larger,
            "same": lambda v: [_amount(v)[0], str(_amount(v)[1])],
        },
        "times": {
            "words": "two amounts in the same unit: how many times the second the first is, the first divided by the "
                     "second",
            "run": _times,
            "same": lambda v: str(_val(v)),
        },
        "unit_ratio": {
            "words": "the units of two amounts of one kind: how many of the smaller unit make one of the larger",
            "run": _unit_ratio,
            "same": lambda v: str(_val(v)),
        },
        "same_count": {
            "words": "how many of the smaller unit make one of the larger, when the two amounts have the same count: "
                     "the first amount is that many times the second",
            "run": lambda ratio: _out(_val(ratio)),
            "same": lambda v: str(_val(v)),
        },
    },
}
