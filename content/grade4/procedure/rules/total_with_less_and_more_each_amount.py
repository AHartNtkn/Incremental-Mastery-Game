"""Grade 4: total_with_less_and_more_each_amount's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The method finds the second amount (b less d1) and the third
(b plus d2) each on its own, then adds the three; all its steps use other skills, so it has only its result.
Amounts are written the way the problems' givens are: counts with their units, larger unit first ("12 kg 240 g", "1,888 g"). The result, like the answer of convert_to_mixed and of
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


RULES = {
    "total_with_less_and_more_each_amount": {
        "result": {
            "words": "the three amounts together: b, b less d1, and b plus d2, added, as [count of the larger unit, "
                     "count of the smaller] in the largest and smallest units the givens use, the smaller count "
                     "less than one of the larger",
            "run": _result,
        },
    },
}
