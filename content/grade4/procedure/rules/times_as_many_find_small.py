"""Grade 4: times_as_many_find_small's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers; an amount with its unit is a string as
written ("16 yd", "17 yd 2 ft"); where a given names the unit the answer is in, the answer is a plain number of that
unit. A count of place-value units is a record keyed by the unit's value, {"10": 9}. A step that sets up the
division gives the two values it works on, [amount, number of units].
"""
import re as _re
from fractions import Fraction as _F

# how many of the smallest unit of each kind make one of each unit
_UNITS = {
    "in": ("length", 1), "ft": ("length", 12), "yd": ("length", 36), "mi": ("length", 63360),
    "mm": ("metric length", 1), "cm": ("metric length", 10), "m": ("metric length", 1000),
    "km": ("metric length", 1000000),
    "g": ("metric mass", 1), "kg": ("metric mass", 1000),
    "oz": ("mass", 1), "lb": ("mass", 16),
    "mL": ("metric capacity", 1), "L": ("metric capacity", 1000),
    "c": ("capacity", 1), "cup": ("capacity", 1), "pt": ("capacity", 2), "qt": ("capacity", 4),
    "gal": ("capacity", 16),
    "s": ("time", 1), "sec": ("time", 1), "min": ("time", 60), "h": ("time", 3600), "hr": ("time", 3600),
    "day": ("time", 86400), "wk": ("time", 604800),
}


_NAMES = {"inch": "in", "inches": "in", "foot": "ft", "feet": "ft", "yard": "yd", "yards": "yd", "mile": "mi",
          "miles": "mi", "pound": "lb", "pounds": "lb", "ounce": "oz", "ounces": "oz", "hour": "h", "hours": "h",
          "minute": "min", "minutes": "min", "second": "s", "seconds": "s", "days": "day", "cups": "cup"}


def _unit(u):
    """A unit's kind and size, from its name as the problems write it."""
    u = str(u).strip().rstrip(".")
    u = _NAMES.get(u, u)
    if u not in _UNITS:
        raise ValueError(f"not a unit: {u!r}")
    return _UNITS[u]


def _amount(v):
    """An amount with its unit, as (kind, how many of the kind's smallest unit)."""
    toks = _re.findall(r"(\d[\d,]*)\s*([A-Za-z]+\.?)", str(v))
    if not toks or _re.sub(r"[\d,\sA-Za-z.]", "", str(v)):
        raise ValueError(f"not an amount: {v!r}")
    kinds, total = set(), 0
    for n, u in toks:
        kind, size = _unit(u)
        kinds.add(kind)
        total += int(n.replace(",", "")) * size
    if len(kinds) != 1:
        raise ValueError(v)
    return kinds.pop(), total


def _plain(q):
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _small(b, k, unit=None):
    if isinstance(b, int) and not isinstance(b, bool):
        return _plain(_F(b, k))
    kind, total = _amount(b)
    if unit is None:
        raise ValueError("no unit to give the answer in")
    ukind, size = _unit(unit)
    if ukind != kind:
        raise ValueError("units of different kinds")
    return _plain(_F(total, size * k))


def _num(v):
    """A whole number written with digits or as counts of place-value units, as the number it is."""
    if isinstance(v, dict):
        return sum(int(p) * n for p, n in v.items())
    return v


def _same(v):
    """Numbers equal in value are equal."""
    return str(_F(v) if isinstance(v, int) else _F(str(v)))


RULES = {
    "times_as_many_find_small": {
        "result": {
            "words": "the unknown amount: the amount divided by the number, in the unit a given names where one does "
                     "(the amount first written in that unit), in any form equal to it",
            "run": _small,
            "same": _same,
        },
        "setup": {
            "words": "the amount as that many equal units, one unit the unknown: the two values to divide, the amount "
                     "and the number of units (either may be written as counts of the same place-value unit)",
            "run": lambda b, k: [b, k],
            "same": lambda v: [_num(x) for x in v],
        },
        "count": {
            "words": "the multiples of the number counted up to the amount, listed: how many there are",
            "run": lambda multiples: len(multiples),
        },
    },
}
