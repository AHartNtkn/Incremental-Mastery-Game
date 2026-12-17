"""Grade 4: measure_relation_true's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written with its unit, as the problems' givens write it
("68 oz"); amounts a step has written in one unit are numbers of it. A relation is "<", "=" or ">", read as the
first amount against the second. The result is [whether the relation holds, the relation that does hold], the second
being the reason.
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


def _verdict(x, y, rel):
    if rel not in ("<", "=", ">"):
        raise ValueError(f"not a relation: {rel!r}")
    s = _sign(x, y)
    return [s == rel, s]


def _result(a, rel, b):
    (ka, x), (kb, y) = _amount(a), _amount(b)
    if ka != kb:
        raise ValueError("not amounts of one kind")
    return _verdict(x, y, rel)


def _answer_ok(result, v):
    """[holds, relation] as worked out; where the relation holds, true alone also gives it (the reason is the relation
    the problem names)."""
    return result == v or (v[0] and result is True)


RULES = {
    "measure_relation_true": {
        "result": {
            "words": "whether the first amount stands in the relation to the second, both written in one unit, and "
                     "as the reason the relation that does hold between them: [true or false, <, = or >]; where it "
                     "holds, true alone (the reason being the relation named)",
            "check": lambda result, a, rel, b: _answer_ok(result, _result(a, rel, b)),
        },
        "test": {
            "words": "two amounts as numbers of one unit, and a relation: whether the first stands in that relation "
                     "to the second, and the relation that does hold: [true or false, <, = or >]; where it holds, "
                     "true alone (the reason being the relation named)",
            "check": lambda result, a, b, rel: _answer_ok(result, _verdict(_val(a), _val(b), rel)),
        },
    },
}
