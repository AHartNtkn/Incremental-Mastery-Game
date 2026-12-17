"""Grade 4: missing_part's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: a whole number as a
number, a fraction "3/4", a mixed number "1 2/10", a decimal "0.4", an amount with its units "2 L 170 mL". The method's
step that subtracts is done by another skill whole (or, in solutions that count up, by a group of steps, one of them
the skill's own whole_rest); writing the result in a unit asked for, or as a decimal, is a skill used after it.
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


def _is_amount(v):
    return isinstance(v, str) and bool(_re.search(r"[A-Za-z]", v))


def _check(result, whole, part, unit=None):
    """The other part, whole minus part, in any form equal to it: a number, fraction, mixed number or decimal; or an
    amount written with units of the whole's kind. A plain number for an amount is a count of the unit given, else of
    the smallest unit the whole and part are written in. Several forms of it, listed together, are each checked."""
    if isinstance(result, list):
        return bool(result) and all(_check(r, whole, part, unit) for r in result)
    if not (_is_amount(whole) or _is_amount(part)):
        return _val(result) == _val(whole) - _val(part)
    if not (_is_amount(whole) and _is_amount(part)):
        raise ValueError("one of the whole and the part has units and the other hasn't")
    (kw, w), (kp, p) = _amount(whole), _amount(part)
    if kw != kp:
        raise ValueError("not amounts of one kind")
    if _is_amount(result):
        kr, r = _amount(result)
        return kr == kw and r == w - p
    count_unit = unit or min(_units_of(whole) + _units_of(part), key=lambda u: _unit(u)[1])
    return _val(result) * _unit(count_unit)[1] == w - p


def _rest(whole, part):
    """The whole ones of the whole that come after the one the part ends in."""
    w, p = _val(whole), _val(part)
    if w.denominator != 1 or p.denominator == 1 or not 0 < p < w:
        raise ValueError("not a whole number and a part of it that ends inside one of its ones")
    return _out(w - (p.numerator // p.denominator + 1))


RULES = {
    "missing_part": {
        "result": {
            "words": "the other part: the whole minus the known part, in any form equal to it (a plain number for "
                     "an amount counts the unit given, else the smallest unit the whole and part are written in)",
            "check": _check,
        },
        "whole_rest": {
            "words": "a whole number and a part of it whose last one is only partly filled: how many whole ones of "
                     "the whole come after that one, the whole minus the part's whole number minus 1",
            "run": _rest,
        },
    },
}
