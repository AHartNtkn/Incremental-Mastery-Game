"""Grade 4: part_plus_less's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Amounts are written the way the givens write them: whole numbers, or an amount in one or two units ("1,050 g",
"3 kg 420 g"). An amount whose unit the givens fix is a plain number in that unit; an amount in two units that a step
leaves as two counts is [count of the larger unit, count of the smaller]. A calculation set up for a later step is
written as the values it works on.
"""
import re as _re
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind (a table of units: facts of the base).
_KINDS = [
    {"in": 1, "ft": 12, "yd": 36, "mi": 63360},
    {"mm": 1, "cm": 10, "m": 1000, "km": 1000000},
    {"oz": 1, "lb": 16},
    {"g": 1, "kg": 1000},
    {"fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
    {"mL": 1, "L": 1000},
    {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
    {"cent": 1, "cents": 1, "dollar": 100, "dollars": 100},
]


def _size(u):
    for k, kind in enumerate(_KINDS):
        if u in kind:
            return k, kind[u]
    raise ValueError(f"unknown unit {u!r}")


def _parts(v):
    """[(count, unit)] of an amount: a number alone is [(n, "")]."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return [(_F(v), "")]
    w = _re.findall(r"([\d,]+)\s*([^\d\s,][^\d,]*?)(?=\s+\d|\s*$)", v.strip())
    if not w or "".join(n + u for n, u in w).replace(" ", "") != v.replace(" ", ""):
        raise ValueError(v)
    return [(_F(n.replace(",", "")), u.strip()) for n, u in w]


def _smallest(v):
    """(the amount in the smallest unit it names, that unit's kind and size), or (n, None, 1) for a number."""
    ps = _parts(v)
    if ps[0][1] == "":
        return ps[0][0], None, 1
    sizes = [_size(u) for _, u in ps]
    if len({k for k, _ in sizes}) != 1:
        raise ValueError(v)
    least = min(s for _, s in sizes)
    return sum(n * s for (n, _), (_, s) in zip(ps, sizes)) / least, sizes[0][0], least


def _together(a, d):
    """Both amounts together, in the smaller unit the givens name (and that unit's kind and size)."""
    (x, k1, s1), (y, k2, s2) = _smallest(a), _smallest(d)
    if k1 != k2:
        raise ValueError("amounts of different kinds")
    s = min(s1, s2)
    x, y = x * s1 / s, y * s2 / s
    if y > x:
        raise ValueError("the difference is more than the amount")
    return 2 * x - y, k1, s


def _check(result, a, d):
    """The total: as a number (in the smaller unit the givens name), as an amount in units, or as [count of the
    larger unit, count of the smaller] in the two units the givens name."""
    t, kind, s = _together(a, d)
    if isinstance(result, bool):
        return False
    if isinstance(result, int):
        return result == t
    if isinstance(result, list):
        units = sorted({u for g in (a, d) for _, u in _parts(g) if u}, key=lambda u: -_size(u)[1])
        if len(result) != 2 or len(units) != 2 or not all(isinstance(c, int) for c in result):
            return False
        big, small = _size(units[0])[1], _size(units[1])[1]
        return result[1] * small < big and result[0] * big + result[1] * small == t * s
    try:
        r, k, rs = _smallest(result)
    except ValueError:
        return False
    return k == kind and r * rs == t * s


def _lead(n):
    """A whole number as the value of its largest place and the rest."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 10:
        raise ValueError(n)
    p = 10 ** (len(str(n)) - 1)
    return [n - n % p, n % p]


def _join(larger, smaller):
    if len(_parts(larger)) != 1 or len(_parts(smaller)) != 1:
        raise ValueError((larger, smaller))
    [(n, u)], [(m, w)] = _parts(larger), _parts(smaller)
    (k1, s1), (k2, s2) = _size(u), _size(w)
    if k1 != k2 or s2 >= s1 or m * s2 >= s1:
        raise ValueError("not a count of a larger unit and less than one of it in a smaller")
    return f"{larger} {smaller}"


RULES = {
    "part_plus_less": {
        "result": {
            "words": "the two amounts together, the first amount and the first less the difference: twice the first "
                     "amount less the difference, in any of the forms above",
            "check": _check,
        },
        "setup": {
            "words": "the subtraction that finds the second amount, set up: what it works on, the first amount and "
                     "the difference, in that order",
            "run": lambda a, d: [a, d],
        },
        "split": {
            "words": "two amounts to be added, each split into the value of its largest place and the rest, to be "
                     "added part by part: [[first's largest place, its rest], [second's largest place, its rest]]",
            "run": lambda a, b: [_lead(a), _lead(b)],
        },
        "join": {
            "words": "a count of the larger unit and a count of the smaller unit less than one of the larger, "
                     "written together as one amount, the larger unit first",
            "run": _join,
        },
    },
}
