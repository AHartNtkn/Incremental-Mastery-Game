"""Grade 4: to_next_group's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written the way the problems' givens are: a count with its
unit ("54 cm", "1 m"), or a plain number where no unit is given. The answer is in the unit of the amounts put
together.
"""
import re
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind.
_UNITS = {
    "length": {"mm": 1, "cm": 10, "m": 1000, "km": 1000000, "in": 1, "ft": 12, "yd": 36, "mi": 63360},
    "mass": {"g": 1, "kg": 1000, "oz": 1, "lb": 16},
    "capacity": {"mL": 1, "L": 1000, "fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
    "time": {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
}
_CUSTOMARY = {"in", "ft", "yd", "mi", "oz", "lb", "fl oz", "c", "pt", "qt", "gal"}


def _size(u):
    for kind, sizes in _UNITS.items():
        if u in sizes:
            return kind, u in _CUSTOMARY, sizes[u]
    raise ValueError(f"unknown unit {u!r}")


def _ratio(a, b):
    """How many of unit b make one of unit a."""
    ka, ca, sa = _size(a)
    kb, cb, sb = _size(b)
    if (ka, ca) != (kb, cb):
        raise ValueError("units of different kinds")
    return _F(sa, sb)


def _amount(v):
    """(count, unit) of an amount; unit None for a plain number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v, None
    m = re.fullmatch(r"(\d[\d,]*)\s*(.*)", str(v).strip())
    if not m:
        raise ValueError(v)
    return int(m[1].replace(",", "")), (m[2] or None)


def _write(n, unit):
    return n if unit is None else f"{n:,} {unit}"


def _to_next(xs, size):
    parts = [_amount(x) for x in xs]
    units = {u for _, u in parts}
    if len(units) != 1:
        raise ValueError("amounts in different units")
    unit = units.pop()
    total = sum(n for n, _ in parts)
    g, gu = _amount(size)
    g = g * (_ratio(gu, unit) if gu != unit else _F(1))
    if g.denominator != 1:
        raise ValueError("a group that isn't a whole number of the amounts' unit")
    g = int(g)
    return _write((-total) % g, unit)


def _setup(xs):
    if len(xs) < 2 or any(_amount(x) != _amount(xs[0]) for x in xs):
        raise ValueError("not equal amounts")
    return [len(xs), xs[0]]


def _same_amount(v):
    try:
        return list(_amount(v))
    except ValueError:
        return v


RULES = {
    "to_next_group": {
        "result": {
            "words": "how much more makes the amounts' total a whole number of groups: the group size (in the "
                     "amounts' unit) less what the total has beyond its whole groups, nothing where it has none",
            "run": _to_next,
            "same": _same_amount,
        },
        "setup": {
            "words": "equal amounts put together, set up as one multiplication: [how many amounts, the amount]",
            "run": _setup,
            "same": lambda v: [v[0], _same_amount(v[1])],
        },
    },
}
