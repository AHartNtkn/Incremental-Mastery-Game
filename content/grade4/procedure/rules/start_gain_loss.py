"""Grade 4: start_gain_loss's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's method is a step of another skill, so the
skill has only its result. An amount is a plain number, or is written with its units as the givens are ("26 m
34 cm"); any way of writing the right amount in units of its kind is right.
"""
import re as _re
from fractions import Fraction as _F

# each unit's size in a common unit of its kind
_SIZE = {
    "mm": (1, "length"), "cm": (10, "length"), "m": (1000, "length"), "km": (1000000, "length"),
    "in": (1, "us length"), "ft": (12, "us length"), "yd": (36, "us length"), "mi": (63360, "us length"),
    "g": (1, "mass"), "kg": (1000, "mass"), "oz": (1, "us mass"), "lb": (16, "us mass"),
    "mL": (1, "capacity"), "L": (1000, "capacity"),
    "c": (1, "us capacity"), "pt": (2, "us capacity"), "qt": (4, "us capacity"), "gal": (16, "us capacity"),
    "s": (1, "time"), "min": (60, "time"), "h": (3600, "time"), "day": (86400, "time"),
}


def _amount(x):
    """(size in the common unit, kind); a plain number is of no unit."""
    if isinstance(x, bool):
        raise ValueError(x)
    if isinstance(x, (int, float)):
        return _F(str(x)), None
    parts = _re.findall(r"([\d.,/]+)\s*([A-Za-z]+)", x)
    if not parts or _re.sub(r"[\d.,/]+\s*[A-Za-z]+", "", x).strip():
        raise ValueError(x)
    kinds = {_SIZE[u][1] for _, u in parts}
    if len(kinds) != 1:
        raise ValueError(x)
    return sum(_F(n.replace(",", "")) * _SIZE[u][0] for n, u in parts), kinds.pop()


def _check(result, start, gain, loss):
    (s, k), (g, kg), (l, kl), (r, kr) = map(_amount, (start, gain, loss, result))
    if len({k, kg, kl, kr}) != 1:
        return False
    return r == s + g - l


RULES = {
    "start_gain_loss": {
        "result": {
            "words": "the end amount: the start amount and the amount gained added, less the amount lost (in any "
                     "units of the amounts' kind)",
            "check": _check,
        },
    },
}
