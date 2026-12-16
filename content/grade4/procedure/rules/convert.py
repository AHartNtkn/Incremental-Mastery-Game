"""Grade 4: convert's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: an amount is the
number of its unit (the unit is given beside it), a whole number as a number, a fraction "3/4", a mixed number
"1 1/3"; a unit is its name as written ("ft", "gal"). Two numbers a step leaves to be multiplied or divided are a
list of the two.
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
    """(family, size in the family's smallest unit) of a unit written as the problems write it."""
    for name in (u, u[:-1] if u.endswith("s") else None):
        if name is None:
            continue
        name = _NAMES.get(name, name)
        for i, fam in enumerate(_FAMILIES):
            if name in fam:
                return i, fam[name]
    raise ValueError(f"unknown unit {u!r}")


def _ratio(big, small):
    """How many of the unit small make one of the unit big (a units table: the facts of the base)."""
    (f1, s1), (f2, s2) = _unit(big), _unit(small)
    if f1 != f2:
        raise ValueError(f"{big} and {small} don't measure the same kind of thing")
    return _F(s1, s2)


def _val(v):
    """An exact number from a value: 12, "1,000", "3/4" or "1 1/3"."""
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


def _out(q):
    """An exact number as the problems write it: a whole number, else a fraction "n/d"."""
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _whole(q):
    if _F(q).denominator != 1:
        raise ValueError(f"{q} is not a whole number")
    return int(q)


def _num_same(v):
    return str(_val(v))


def _pair_same(v):
    return sorted(str(_val(x)) for x in v)


def _result(q=None, unit=None, to=None, a=None, b=None):
    if q is None:
        r = _ratio(a, b)
        return _out(max(r, 1 / r))
    r = _ratio(unit, to)
    if r <= 1:
        raise ValueError(f"{to} is not smaller than {unit}")
    return _out(_val(q) * r)


def _result_check(result, q=None, unit=None, to=None, a=None, b=None):
    """The result as a number of the smaller unit, or as that amount written with its unit ("4,000 mL")."""
    want = _val(_result(q, unit, to, a, b))
    if isinstance(result, str):
        m = _re.fullmatch(r"([\d,]+(?: \d+/\d+)?|\d+/\d+) ([A-Za-z][A-Za-z ]*)", result.strip())
        if m:
            if q is None or _unit(m[2]) != _unit(to):
                return False
            result = m[1]
    return _val(result) == want


def _split(q):
    q = _val(q)
    w = q.numerator // q.denominator
    if w == 0 or w == q:
        raise ValueError(f"{q} is not a mixed number")
    return [w, _out(q - w)]


def _split_up(q):
    q = _val(q)
    w = q.numerator // q.denominator + 1
    if q.denominator == 1:
        raise ValueError(f"{q} is a whole number")
    return [w, _out(w - q)]


RULES = {
    "convert": {
        "result": {
            "words": "given an amount q of one unit and a smaller unit of the same kind: q times how many of the "
                     "smaller unit make one of the larger, as a number of the smaller unit (or that amount written "
                     "with the smaller unit's name); given only two units a and b of the same kind: how many times "
                     "as much one of the larger is as one of the smaller",
            "check": _result_check,
        },
        "multiple": {
            "words": "an amount q that is a whole number of times a known amount of the same unit, and what the known "
                     "amount is in the smaller unit: the two numbers to multiply, how many of the known amount make "
                     "q and what the known amount is in the smaller unit (in either order)",
            "run": lambda q, of, worth: [_whole(_val(q) / _val(of)), worth],
            "same": _pair_same,
        },
        "share": {
            "words": "an amount q that is an equal share of a known amount of the same unit, and what the known "
                     "amount is in the smaller unit: the two numbers to divide, what the known amount is in the "
                     "smaller unit and how many shares of size q make it, in that order",
            "run": lambda q, of, worth: [worth, _whole(_val(of) / _val(q))],
        },
        "regroup": {
            "words": "an amount q and a smaller amount of the same unit that it is a whole number of times: that "
                     "number of times and the smaller amount, the two numbers to multiply (in either order)",
            "run": lambda q, of: [_whole(_val(q) / _val(of)), of],
            "same": _pair_same,
        },
        "times": {
            "words": "two numbers to multiply: their product",
            "run": lambda a, b: _out(_val(a) * _val(b)),
            "same": _num_same,
        },
        "divide": {
            "words": "two numbers to divide, the amount and the number of equal shares: the size of one share",
            "run": lambda a, b: _out(_val(a) / _val(b)),
            "same": _num_same,
        },
        "part": {
            "words": "a fraction q of the larger unit and how many of the smaller unit make one of the larger: q of "
                     "that many, as a number of the smaller unit (where q's denominator is that many, q's numerator)",
            "run": lambda q, ratio: _out(_val(q) * _val(ratio)),
            "same": _num_same,
        },
        "split": {
            "words": "a mixed number q of the larger unit: its whole number and its fraction, the two amounts that "
                     "make it, in that order",
            "run": _split,
        },
        "split_up": {
            "words": "a mixed number q of the larger unit: the next whole number above it and what must be taken "
                     "from that whole number to leave q, in that order",
            "run": _split_up,
        },
        "sum": {
            "words": "the two parts of an amount, each in the smaller unit: the whole amount in the smaller unit, "
                     "their sum",
            "run": lambda a, b: _out(_val(a) + _val(b)),
            "same": _num_same,
        },
        "difference": {
            "words": "an amount in the smaller unit and a part to take from it, in the smaller unit: what is left",
            "run": lambda a, b: _out(_val(a) - _val(b)),
            "same": _num_same,
        },
        "via": {
            "words": "one of the larger unit is `ratio` of a middle unit, and `n` of the middle unit are `worth` of "
                     "the smaller unit: one of the larger unit in the smaller unit, ratio × worth ÷ n",
            "run": lambda ratio, n, worth: _out(_val(ratio) * _val(worth) / _val(n)),
            "same": _num_same,
        },
    },
}
