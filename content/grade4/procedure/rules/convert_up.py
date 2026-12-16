"""Grade 4: convert_up's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are numbers in the units the problem names: a whole number, a
fraction "3/12", a mixed number "2 1/4" or a decimal "0.01" as written.
"""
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


def _value(v):
    """The exact number a whole number, fraction, mixed number or decimal is."""
    if isinstance(v, bool):
        raise ValueError("not a number")
    if isinstance(v, int):
        return _F(v)
    s = str(v).strip().replace(",", "")
    if " " in s:
        w, f = s.split()
        return int(w) + _F(f)
    return _F(s)


def _form(v):
    """One form for equal numbers."""
    return str(_value(v))


def _num(q):
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _larger(q, unit, to):
    r = _ratio(to, unit)
    if r <= 1:
        raise ValueError("not a larger unit")
    return _num(_F(q) / r)


def _groups(q, ratio):
    if q % ratio:
        raise ValueError("not a whole number of groups")
    return [q // ratio, ratio]


def _rename(groups, ratio):
    n, size = groups
    if size != ratio:
        raise ValueError("groups of another size")
    return n


def _decimal(fraction):
    f = str(fraction).split("/")
    n, d = int(f[0]), int(f[1])
    places = len(str(d)) - 1
    if d != 10 ** places or places == 0:
        raise ValueError("not tenths, hundredths or thousandths")
    return f"{n // d}.{n % d:0{places}d}"


RULES = {
    "convert_up": {
        "result": {
            "words": "the amount in the larger unit: the amount divided by how many of the smaller unit make one of "
                     "the larger, in any form of that number",
            "run": _larger,
            "same": _form,
        },
        "groups": {
            "words": "an amount that is a whole number of larger units, written as [how many groups, the size of "
                     "one group], each group being as many of the smaller unit as make one larger",
            "run": _groups,
        },
        "rename": {
            "words": "groups of the smaller unit, each one larger unit in size, renamed as that many larger units",
            "run": _rename,
        },
        "as_part": {
            "words": "the amount as a fraction of one larger unit: the amount over how many of the smaller unit make "
                     "one larger (that many of the equal parts the larger unit is cut into), in any form of that "
                     "number",
            "run": lambda q, ratio: _num(_F(q, ratio)),
            "same": _form,
        },
        "decimal": {
            "words": "a fraction in tenths, hundredths or thousandths written as a decimal with that many places",
            "run": _decimal,
        },
    },
}
