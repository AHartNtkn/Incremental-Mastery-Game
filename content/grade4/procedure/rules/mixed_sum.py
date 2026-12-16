"""Grade 4: mixed_sum's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount in one or two units is written as the problems' givens write
it, larger unit first ("9 gal 2 qt", "2,500 m"); a count of a unit the step's role fixes (the larger or the smaller
unit of the problem) is a plain number; an amount another skill leaves as [count of the larger unit, count of the
smaller unit] is that list. A whole number may also be written as counts of place-value units ({"100": 10}).
"""
import re as _re
from fractions import Fraction as _F

# Each kind of measure, smallest unit first, with each unit's size in the smallest unit of its kind. Metric and
# customary units of one kind are different kinds here, since they don't convert into each other by whole numbers.
_KINDS = [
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
    "ounce": "oz", "pound": "lb", "lbs": "lb", "milliliter": "mL", "ml": "mL", "liter": "L", "l": "L",
    "cup": "c", "pint": "pt", "quart": "qt", "gallon": "gal", "second": "s", "sec": "s", "minute": "min",
    "hour": "h", "hr": "h", "days": "day", "d": "day", "wk": "week", "yr": "year", "dollars": "dollar",
    "cents": "cent",
}


def _unit(u):
    """(kind, size) of a unit name as the problems write it, and its usual name."""
    u = u.strip()
    for name in (u, u[:-1] if u.endswith("s") and len(u) > 2 else None):
        if name is None:
            continue
        name = _NAMES.get(name, name)
        for i, kind in enumerate(_KINDS):
            if name in kind:
                return i, kind[name], name
    raise ValueError(f"unknown unit {u!r}")


def _ratio(larger, smaller):
    """How many of the smaller unit make one of the larger, a whole number above 1."""
    (k1, s1, _), (k2, s2, _) = _unit(larger), _unit(smaller)
    if k1 != k2 or s1 % s2 or s1 <= s2:
        raise ValueError(f"{larger} is not a whole number of {smaller}")
    return s1 // s2


def _next_up(u):
    """The unit just larger than u in its kind."""
    k, s, _ = _unit(u)
    bigger = sorted((size, name) for name, size in _KINDS[k].items() if size > s)
    if not bigger:
        raise ValueError(f"no unit larger than {u}")
    return bigger[0][1]


def _num(v):
    """An exact number from 12, "1,000", "3/4", "1 1/3" or counts of place-value units {"100": 10}."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if isinstance(v, dict):
        return sum(_F(int(k)) * _num(c) for k, c in v.items())
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if " " in s:
            w, f = s.split(" ")
            return int(w) + _F(f)
        return _F(s)
    raise ValueError(v)


_NUMBER = _re.compile(r"\d[\d,]*(?: \d+/\d+)?|\d+/\d+")


def _parts(amount):
    """An amount written with its units, as [(count, unit)] in the order written: "9 gal 2 qt"."""
    s, out = amount.strip(), []
    while s:
        m = _NUMBER.match(s)
        if not m:
            raise ValueError(amount)
        n, s = _num(m[0]), s[m.end():].strip()
        u = _re.match(r"[A-Za-z]+(?: oz)?", s)
        if not u:
            raise ValueError(amount)
        out.append((n, _unit(u[0])[2]))
        s = s[u.end():].strip()
    if not out:
        raise ValueError(amount)
    return out


def _write(n):
    n = _F(n)
    if n.denominator != 1:
        raise ValueError(n)
    return f"{int(n):,}"


def _counts(v):
    """A count, or several counts to add (a list), as one number."""
    return sum(_num(x) for x in v) if isinstance(v, list) else _num(v)


def _add(units, larger=0, smaller=0):
    big, small = units
    r = _ratio(big, small)
    total = _counts(larger) * r + _counts(smaller)
    if total.denominator != 1:
        raise ValueError("not a whole number of the smaller unit")
    a, b = divmod(int(total), r)
    if a and b:
        return f"{_write(a)} {big} {_write(b)} {small}"
    return f"{_write(a)} {big}" if a else f"{_write(b)} {small}"


def _same_amount(v):
    """An amount as its nonzero parts, so that "10 gal 0 qt" and "10 gal" are one."""
    if isinstance(v, str):
        return sorted([str(n), u] for n, u in _parts(v) if n)
    return v


def _split(count, need):
    count, need = _num(count), _num(need)
    if not 0 < need <= count:
        raise ValueError("the part needed is not a part of the count")
    return [int(need), int(count - need)]


def _value(parts):
    """An amount's size in the smallest unit of its kind, and the kind."""
    kinds = {_unit(u)[0] for _, u in parts}
    if len(kinds) != 1:
        raise ValueError("amounts of different kinds")
    return sum(n * _unit(u)[1] for n, u in parts), kinds.pop()


def _result_check(result, xs, unit="any", **_):
    """The total of xs. unit "mixed": in the larger and the smaller unit, the smaller part less than one of the
    larger (the larger unit is the largest unit of xs, or the unit just above where xs are all in one unit). A named
    unit: in that unit. "any": in any unit of the kind, or in two units with the smaller part less than one of the
    larger. A number is a count of the named unit, else of the smallest unit of xs; a list [a, b] is a count of the
    larger and of the smaller unit."""
    given = [p for x in xs for p in _parts(x)]
    total, kind = _value(given)
    sizes = sorted({(_unit(u)[1], u) for _, u in given})
    small = sizes[0][1]
    big = sizes[-1][1] if len(sizes) > 1 else _next_up(small)
    if isinstance(result, list):
        if len(result) != 2:
            return False
        got = [(_num(result[0]), big), (_num(result[1]), small)]
    elif isinstance(result, str):
        got = _parts(result)
    else:
        got = [(_num(result), small if unit in ("any", "mixed") else _unit(unit)[2])]
    value, k = _value(got)
    if k != kind or value != total:
        return False
    names = [u for _, u in got]
    if len(set(names)) != len(names) or len(got) > 2:
        return False
    if unit not in ("any", "mixed"):
        return names == [_unit(unit)[2]]
    if unit == "mixed" and not set(names) <= {big, small}:
        return False
    if len(got) == 2:
        (_, u1), (n2, u2) = got
        return n2 < _ratio(u1, u2)
    return unit == "any" or names[0] == big or got[0][0] < _ratio(big, small)


RULES = {
    "mixed_sum": {
        "result": {
            "words": "the total of the amounts. Where the answer is wanted in two units: in the larger and the "
                     "smaller unit, the smaller part less than one of the larger (the larger unit being the "
                     "largest unit the amounts use, or the unit just above where they all use one unit); where it "
                     "is wanted in a named unit: in that unit; where any unit will do: in one unit, or in two with "
                     "the smaller part less than one of the larger",
            "check": _result_check,
        },
        "split": {
            "words": "a count of the smaller unit and the part of it that makes up one larger unit with another "
                     "amount: the count broken into [that part, what is left]",
            "run": _split,
        },
        "add": {
            "words": "counts of the larger unit and counts of the smaller unit, added together: the total in the "
                     "larger and the smaller unit, every whole larger unit the smaller counts make renamed as one "
                     "of the larger, so the smaller part is less than one larger unit (a part that is 0 left out)",
            "run": _add,
            "same": _same_amount,
        },
    },
}
