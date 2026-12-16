"""Grade 4: missing_part_via_rate's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written with their units as the problems' givens write them
("3 L", "2 kg 710 g"); the rate is "1 L = 1 kg", how much of the second unit one of the first is; an amount whose unit
is fixed is a plain number of the part's smallest unit. The skill's own step writes the whole in the part's kind by
the rate; its other steps use other skills whole.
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


def _rate(rate):
    """"1 L = 1 kg" as (the first amount, the second amount)."""
    a, b = (s.strip() for s in rate.split("="))
    return _amount(a), _amount(b)


def _check(result, whole, rate, part):
    """The other part, the whole in the part's kind minus the part: an amount with units of the part's kind, or a
    plain number of the part's (smallest) unit."""
    (k1, r1), (k2, r2) = _rate(rate)
    kw, w = _amount(whole)
    kp, p = _amount(part)
    if kw != k1 or kp != k2:
        raise ValueError("the rate doesn't go from the whole's kind to the part's")
    want = w / r1 * r2 - p
    if isinstance(result, str) and _re.search(r"[A-Za-z]", result):
        kr, r = _amount(result)
        return kr == kp and r == want
    return _val(result) * min(_unit(u)[1] for u in _units_of(part)) == want


def _apply_rate(whole, rate):
    """The whole in the rate's second unit: as many of the rate's second amount as the whole holds of its first."""
    (k1, r1), _ = _rate(rate)
    kw, w = _amount(whole)
    if kw != k1:
        raise ValueError("the rate doesn't start from the whole's kind")
    second = rate.split("=")[1].strip()
    parts = _re.findall(rf"({_NUM}) ([A-Za-z][A-Za-z]*(?: oz)?)", second)
    if len(parts) != 1:
        raise ValueError("the rate's second amount is not in one unit")
    (n2, u2), = parts
    return f"{_out(w / r1 * _val(n2))} {u2}"


RULES = {
    "missing_part_via_rate": {
        "result": {
            "words": "the other part: the whole written in the part's unit by the rate, minus the part, in any form "
                     "equal to it (a plain number is a count of the part's smallest unit)",
            "check": _check,
        },
        "apply_rate": {
            "words": "the whole and the rate: the whole written in the rate's second unit, as many of the rate's "
                     "second amount as the whole holds of its first",
            "run": _apply_rate,
            "same": lambda v: [str(x) for x in _amount(v)],
        },
    },
}
