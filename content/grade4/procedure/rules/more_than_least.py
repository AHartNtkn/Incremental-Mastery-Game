"""Grade 4: more_than_least's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written as the problems write it, a number with its unit
or a count of two units ("35 kg", "29,238 g", "29 kg 38 g"). Its steps are all steps of other skills, so it has only
"result".
"""
import re
from fractions import Fraction as _F

# Each unit as (what it measures, how many of that measure's smallest unit here it is).
_UNITS = {
    "g": ("mass", 1), "kg": ("mass", 1000),
    "oz": ("weight", 1), "lb": ("weight", 16),
    "mm": ("length", 1), "cm": ("length", 10), "m": ("length", 1000), "km": ("length", 1000000),
    "in": ("imperial length", 1), "ft": ("imperial length", 12), "yd": ("imperial length", 36),
    "mi": ("imperial length", 63360),
    "ml": ("capacity", 1), "l": ("capacity", 1000),
    "c": ("liquid", 1), "pt": ("liquid", 2), "qt": ("liquid", 4), "gal": ("liquid", 16),
    "sec": ("time", 1), "s": ("time", 1), "min": ("time", 60), "h": ("time", 3600), "hr": ("time", 3600),
}
_NAMES = {"gram": "g", "kilogram": "kg", "ounce": "oz", "pound": "lb", "millimeter": "mm", "centimeter": "cm",
          "meter": "m", "kilometer": "km", "inch": "in", "inche": "in", "foot": "ft", "feet": "ft", "yard": "yd",
          "mile": "mi", "milliliter": "ml", "liter": "l", "cup": "c", "pint": "pt", "quart": "qt",
          "gallon": "gal", "second": "sec", "minute": "min", "hour": "h"}


def _unit(u):
    u = u.strip().rstrip(".").lower()
    u = _NAMES.get(u, _NAMES.get(u[:-1], u) if u.endswith("s") and u not in _UNITS else u)
    return u, _UNITS[u]


def _amount(a):
    """An amount, one unit or several ("29 kg 38 g"), as (what it measures, exact size in the smallest unit)."""
    parts = re.findall(r"(\d[\d,]*(?:\.\d+)?(?:\s+\d+/\d+)?|\d+/\d+)\s*([A-Za-z]+\.?)", str(a))
    if not parts or re.sub(r"[\d,./\sA-Za-z]", "", str(a)):
        raise ValueError(a)
    kind, total = None, _F(0)
    for n, u in parts:
        _, (k, f) = _unit(u)
        if kind not in (None, k):
            raise ValueError(a)
        kind = k
        n = n.replace(",", "")
        m = re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", n)
        total += (int(m[1]) + _F(int(m[2]), int(m[3])) if m else _F(n)) * f
    return kind, total



def _result(a, others):
    kind, big = _amount(a)
    least = min((_amount(o) for o in others), key=lambda t: t[1])
    if least[0] != kind or least[1] > big:
        raise ValueError((a, others))
    return f"{big - least[1]} {min((u for u, (k, f) in _UNITS.items() if k == kind and f == 1))}"


def _same(v):
    kind, size = _amount(v)
    return [kind, str(size)]


RULES = {
    "more_than_least": {
        "result": {
            "words": "how much more a is than the least of the others: the others compared to find the least, then "
                     "that least taken from a; written in any units that make the same amount",
            "run": _result,
            "same": _same,
        },
    },
}
