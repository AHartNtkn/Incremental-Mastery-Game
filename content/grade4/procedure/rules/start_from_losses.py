"""Grade 4: start_from_losses's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount with its units is written as given ("61 kg 760 g"); the start
amount, in the unit asked for, is a plain number. The skill's own step sets up the addition that later steps do: the
end amount and every amount lost, the values that addition works on.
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


def _num(q):
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _amount(x):
    """(size in the common unit, kind) of an amount written with its units."""
    parts = _re.findall(r"([\d.,/]+)\s*([A-Za-z]+)", x)
    if not parts or _re.sub(r"[\d.,/]+\s*[A-Za-z]+", "", x).strip():
        raise ValueError(x)
    kinds = {_SIZE[u][1] for _, u in parts}
    if len(kinds) != 1:
        raise ValueError(x)
    return sum(_F(n.replace(",", "")) * _SIZE[u][0] for n, u in parts), kinds.pop()


def _start(end, losses, unit):
    size, kind = _amount(end)
    for x in losses:
        s, k = _amount(x)
        if k != kind:
            raise ValueError(x)
        size += s
    if _SIZE[unit][1] != kind:
        raise ValueError(unit)
    return _num(size / _SIZE[unit][0])


RULES = {
    "start_from_losses": {
        "result": {
            "words": "the start amount, in the unit asked for: the end amount and every amount lost on the way to it, "
                     "added",
            "run": _start,
        },
        "setup": {
            "words": "the start was more than the end by everything lost, so it is the end amount and the amounts lost "
                     "added: those amounts, the values the addition works on",
            "run": lambda end, losses: [end, *losses],
            "same": sorted,
        },
    },
}
