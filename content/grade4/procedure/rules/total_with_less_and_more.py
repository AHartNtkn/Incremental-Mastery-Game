"""Grade 4: total_with_less_and_more's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written the way the problems' givens are: counts with their
units, larger unit first ("12 kg 240 g", "1,888 g"). The result, like the answer of convert_to_mixed and of
mixed_difference in two units, is [count of the larger unit, count of the smaller], in the largest and smallest units
the givens use; a plain number where they use one unit only.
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
            return (kind, u in _CUSTOMARY), sizes[u]
    raise ValueError(f"unknown unit {u!r}")


def _parts(q):
    """[(count, unit)] of an amount written in one or more units."""
    ps = re.findall(r"(\d[\d,]*)\s*([A-Za-z][A-Za-z ]*?)(?=\s+\d|$)", str(q).strip())
    if not ps:
        raise ValueError(q)
    return [(int(n.replace(",", "")), u) for n, u in ps]


def _write(parts):
    return " ".join(f"{n:,} {u}" for n, u in parts)


def _result(b, d1, d2):
    ps = [p for q in (b, d1, d2) for p in _parts(q)]
    kinds = {_size(u)[0] for _, u in ps}
    if len(kinds) != 1:
        raise ValueError("units of different kinds")
    sizes = {u: _size(u)[1] for _, u in ps}
    small = min(sizes, key=sizes.get)
    large = max(sizes, key=sizes.get)

    def value(q):
        return sum(n * _F(sizes[u], sizes[small]) for n, u in _parts(q))

    v = 3 * value(b) - value(d1) + value(d2)
    if v < 0 or v.denominator != 1:
        raise ValueError(v)
    v = int(v)
    if large == small:
        return v
    r = sizes[large] // sizes[small]
    return list(divmod(v, r))


def _split(n, amount):
    return [[n, _write([p])] for p in _parts(amount)]


def _join(parts):
    ps = [p for q in parts for p in _parts(q)]
    ps.sort(key=lambda p: -_size(p[1])[1])
    if len({u for _, u in ps}) != len(ps):
        raise ValueError("two parts in one unit")
    return _write(ps)


def _same_amount(v):
    try:
        return sorted(_parts(v), key=lambda p: -_size(p[1])[1])
    except (ValueError, TypeError):
        return v


RULES = {
    "total_with_less_and_more": {
        "result": {
            "words": "the three amounts together: three times b, less d1, plus d2, as [count of the larger unit, "
                     "count of the smaller] in the largest and smallest units the givens use, the smaller count "
                     "less than one of the larger",
            "run": _result,
        },
        "regroup": {
            "words": "the three amounts' total set up as three times b and a difference to take off: "
                     "[[3, b], [d1, d2]], meaning three of b, less d1 minus d2",
            "run": lambda b, d1, d2: [[3, b], [d1, d2]],
            "same": lambda v: [[v[0][0], _same_amount(v[0][1])], [_same_amount(x) for x in v[1]]],
        },
        "split": {
            "words": "a number times an amount in two units, split into a multiplication for each unit: "
                     "[[the number, the larger part], [the number, the smaller part]]",
            "run": _split,
            "same": lambda v: [[a, _same_amount(x)] for a, x in v],
        },
        "join": {
            "words": "amounts each in one unit, written together as one amount, larger unit first",
            "run": _join,
            "same": _same_amount,
        },
    },
}
