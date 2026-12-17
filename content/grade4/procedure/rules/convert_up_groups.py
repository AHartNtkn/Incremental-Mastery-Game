"""Grade 4: convert_up_groups's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount in units is text as written ("52 week 1 day"); the larger
unit's count first, then what is left in the unit both are counted in. A bare number is that many of the unit asked
for. Groups are written [how many groups, the size of one group].
"""
import re
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind, so that one unit's size over another's is how many of the
# second make one of the first. Plural spellings name the same unit.
_UNITS = {
    "length": {"mm": 1, "cm": 10, "m": 1000, "km": 1000000,
               "in": 1, "ft": 12, "yd": 36, "mi": 63360},
    "mass": {"g": 1, "kg": 1000, "oz": 1, "lb": 16},
    "capacity": {"mL": 1, "L": 1000, "fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
    "time": {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800, "year": 31536000},
}
_SPELLINGS = {"sec": "s", "second": "s", "seconds": "s", "minute": "min", "minutes": "min", "mins": "min",
              "hr": "h", "hour": "h", "hours": "h", "hrs": "h", "days": "day", "weeks": "week", "years": "year",
              "inch": "in", "inches": "in", "foot": "ft", "feet": "ft", "yard": "yd", "yards": "yd",
              "mile": "mi", "miles": "mi", "pound": "lb", "pounds": "lb", "lbs": "lb", "ounce": "oz",
              "ounces": "oz", "cup": "c", "cups": "c", "pint": "pt", "pints": "pt", "quart": "qt",
              "quarts": "qt", "gallon": "gal", "gallons": "gal", "l": "L", "ml": "mL"}
# Metric and customary units of one kind don't convert into each other by a whole number; they are kept apart.
_SYSTEM = {"in": "c", "ft": "c", "yd": "c", "mi": "c", "oz": "c", "lb": "c", "fl oz": "c", "c": "c", "pt": "c",
           "qt": "c", "gal": "c"}


def _unit(name):
    """(kind, system, size) of a unit name."""
    u = _SPELLINGS.get(name.strip(), name.strip())
    for kind, sizes in _UNITS.items():
        if u in sizes:
            return kind, _SYSTEM.get(u, "m") if kind != "time" else "t", sizes[u]
    raise ValueError(f"unknown unit {name!r}")


def _ratio(larger, smaller):
    """How many of the smaller unit make one of the larger."""
    k1, s1, a = _unit(larger)
    k2, s2, b = _unit(smaller)
    if (k1, s1) != (k2, s2):
        raise ValueError("units of different kinds")
    return _F(a, b)


def _parts(q):
    ps = re.findall(r"(\d[\d,]*)\s*(fl oz|[A-Za-z]+)", q)
    if not ps:
        raise ValueError(f"no amount in {q!r}")
    return [(int(n.replace(",", "")), _SPELLINGS.get(u, u)) for n, u in ps]


def _size(q):
    """An amount in units, as (kind, system, its size in the smallest unit of its kind)."""
    ps = _parts(q)
    kinds = {_unit(u)[:2] for _, u in ps}
    if len(kinds) != 1:
        raise ValueError("units of different kinds")
    return kinds.pop(), sum(n * _unit(u)[2] for n, u in ps)


def _form(q):
    """One form for an amount in units: its parts that aren't 0, each unit in one spelling."""
    return [[n, u] for n, u in _parts(q) if n]


def _common(unit, to):
    """The largest unit of their kind that both units are a whole number of."""
    k, s, a = _unit(unit)
    k2, s2, b = _unit(to)
    if (k, s) != (k2, s2):
        raise ValueError("units of different kinds")
    fits = [(size, u) for u, size in _UNITS[k].items() if _unit(u)[:2] == (k, s) and a % size == 0 and b % size == 0]
    return max(fits)[1]


def _result(q, unit, to):
    c = _common(unit, to)
    whole, left = divmod(q * _unit(unit)[2], _unit(to)[2])
    left = left // _unit(c)[2]
    return f"{whole} {to}" + (f" {left} {c}" if left else "")


def _restate(result, q, unit):
    (kind, size) = _size(result)
    parts = _parts(result)
    return (len(parts) == 1 and kind == _unit(unit)[:2] and size == q * _unit(unit)[2]
            and _unit(parts[0][1])[2] < _unit(unit)[2])


def _name(division, larger, smaller):
    whole, left = division
    if _ratio(larger, smaller) <= left:
        raise ValueError("what is left is not less than one larger unit")
    return f"{whole} {larger}" + (f" {left} {smaller}" if left else "")


def _groups(q, ratio):
    if q % ratio:
        raise ValueError("not a whole number of groups")
    return [q // ratio, ratio]


def _rename(groups, ratio):
    n, size = groups
    if size != ratio:
        raise ValueError("groups of another size")
    return n


def _answer(v, to):
    """An answer as its parts that aren't 0; a bare number is that many of the unit asked for."""
    if isinstance(v, int) and not isinstance(v, bool):
        return [[v, _SPELLINGS.get(to, to)]] if v else []
    if isinstance(v, str) and v.replace(",", "").isdigit():
        return _answer(int(v.replace(",", "")), to)
    return _form(v)


RULES = {
    "convert_up_groups": {
        "result": {
            "words": "the amount as whole units of the unit asked for and what is left, counted in the largest unit "
                     "that both the amount's unit and the unit asked for are a whole number of; what is left is less "
                     "than one unit asked for and is left out when it is 0",
            "check": lambda result, q, unit, to: _answer(result, to) == _form(_result(q, unit, to)),
        },
        "groups": {
            "words": "the amount, in the smaller unit, as equal groups each as many of the smaller unit as make one "
                     "larger: [how many groups, the size of one group], where it is a whole number of them",
            "run": _groups,
        },
        "rename": {
            "words": "groups of the smaller unit, each one larger unit in size, renamed as that many larger units",
            "run": _rename,
        },
        "restate": {
            "words": "the amount written in a smaller unit of its kind: the same amount, as one count of one smaller "
                     "unit",
            "check": _restate,
        },
        "name": {
            "words": "the quotient and remainder of the amount, in the smaller unit, divided by the larger unit's "
                     "size in the smaller unit, named as that many larger units and the remainder in the smaller "
                     "unit",
            "run": _name,
            "same": _form,
        },
    },
}
