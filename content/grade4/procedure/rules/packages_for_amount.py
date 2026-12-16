"""Grade 4: packages_for_amount's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

An amount is written the way the givens write it, a number and its unit ("2 1/2 lb", "90 oz"); an amount whose unit
an earlier step fixed is a plain number in that unit. A count of packages is a whole number; whether some count of
packages holds enough is true or false.
"""
import re as _re
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind (a table of units: facts of the base). A square unit's size is
# the square of its side's.
_KINDS = [
    {"in": 1, "ft": 12, "yd": 36, "mi": 63360},
    {"mm": 1, "cm": 10, "m": 1000, "km": 1000000},
    {"oz": 1, "lb": 16},
    {"mg": 1, "g": 1000, "kg": 1000000},
    {"fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
    {"mL": 1, "L": 1000},
    {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
]
_KINDS += [{u + "²": s * s for u, s in k.items()} for k in _KINDS[:2]]


def _num(s):
    s = s.replace(",", "")
    m = _re.fullmatch(r"(\d+) (\d+/\d+)", s)
    return int(m[1]) + _F(m[2]) if m else _F(s)


def _amount(v):
    """(number, unit or None) of an amount written "2 1/2 lb", or of a plain number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v), None
    m = _re.fullmatch(r"\s*([\d,]+(?:\.\d+)?(?: \d+/\d+)?|\d+/\d+)\s*(.*?)\s*", v)
    if not m:
        raise ValueError(v)
    return _num(m[1]), (m[2] or None)


def _size(u):
    for k, kind in enumerate(_KINDS):
        if u in kind:
            return k, kind[u]
    raise ValueError(f"unknown unit {u!r}")


def _common(a, b):
    """Two amounts as numbers of one unit (where one has no unit, it is taken to be in the other's)."""
    (x, u), (y, w) = _amount(a), _amount(b)
    if u and w and u != w:
        (k1, s1), (k2, s2) = _size(u), _size(w)
        if k1 != k2:
            raise ValueError("amounts of different kinds")
        x, y = x * s1, y * s2
    return x, y


def _count(v):
    if isinstance(v, bool) or not isinstance(v, int) or v < 1:
        raise ValueError(v)
    return v


def _fewest(size, amount):
    s, a = _common(size, amount)
    if s <= 0:
        raise ValueError(size)
    q = a / s
    return int(-(-q.numerator // q.denominator))


def _enough(size, amount, count):
    s, a = _common(size, amount)
    return _count(count) * s >= a


def _fewest_tried(enough):
    """The least count tried that holds enough, where the count one less was tried and doesn't (or it is 1)."""
    tried = {_count(int(c)): v for c, v in enough.items()}
    ok = [c for c, v in tried.items() if v is True]
    if not ok:
        raise ValueError("no count tried holds enough")
    c = min(ok)
    if c > 1 and tried.get(c - 1) is not False:
        raise ValueError("the count one less has not been shown too few")
    return c


RULES = {
    "packages_for_amount": {
        "result": {
            "words": "the fewest packages that hold at least the amount needed: with both in one unit, the amount "
                     "needed divided by what one package holds, rounded up to a whole number",
            "run": _fewest,
        },
        "try": {
            "words": "whether that many packages hold at least the amount needed: the count times what one package "
                     "holds, compared with the amount needed (both in one unit)",
            "run": _enough,
        },
        "fewest": {
            "words": "from counts of packages tried, each marked whether it holds enough: the least count that "
                     "holds enough, the count one less having been found too few",
            "run": _fewest_tried,
        },
    },
}
