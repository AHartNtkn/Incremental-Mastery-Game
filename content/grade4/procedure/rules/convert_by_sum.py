"""Grade 4: convert_by_sum's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount in a known unit is a number; a fraction is "n/d" and a mixed
number "w n/d", as the problems' givens write them.
"""
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind: how many of the smaller make one of the larger is the quotient
# of the two sizes.
_SIZE = {
    "length": {"mi": 63360, "yd": 36, "ft": 12, "in": 1},
    "metric length": {"km": 100000, "m": 100, "cm": 1, "mm": _F(1, 10)},
    "mass": {"kg": 1000, "g": 1},
    "weight": {"lb": 16, "oz": 1},
    "metric capacity": {"L": 1000, "mL": 1},
    "capacity": {"gal": 16, "qt": 4, "pt": 2, "c": 1},
    "time": {"week": 604800, "day": 86400, "h": 3600, "min": 60, "s": 1},
    "money": {"dollar": 100, "cent": 1},
}
_ALIAS = {"days": "day", "weeks": "week", "hr": "h", "hour": "h", "hours": "h", "minute": "min", "minutes": "min",
          "sec": "s", "second": "s", "seconds": "s", "l": "L", "ml": "mL", "cups": "c", "cup": "c",
          "dollars": "dollar", "cents": "cent"}


def _unit(u):
    return _ALIAS.get(u, u)


def _ratio(big, small):
    """How many of the smaller unit make one of the larger."""
    big, small = _unit(big), _unit(small)
    for kind in _SIZE.values():
        if big in kind and small in kind:
            return _num(_F(kind[big]) / _F(kind[small]))
    raise ValueError(f"{big} and {small} don't measure the same kind of thing")


def _num(q):
    """An exact number as a whole number where it is one, else as a fraction or mixed number string."""
    q = _F(q)
    if q.denominator == 1:
        return int(q)
    w, r = divmod(q.numerator, q.denominator)
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _q(v):
    """A whole number, "n/d" or "w n/d" as an exact number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if isinstance(v, str):
        parts = v.replace(",", "").split()
        if len(parts) == 1:
            return _F(parts[0])
        if len(parts) == 2 and "/" in parts[1] and "/" not in parts[0]:
            return _F(parts[0]) + _F(parts[1])
    raise ValueError(v)


def _split_ok(parts, q):
    """Parts that add up to q: at least two, each a whole number or a fraction less than one, at most one fraction."""
    if not isinstance(parts, list) or len(parts) < 2:
        return False
    vals = [_q(p) for p in parts]
    fracs = [v for v in vals if v.denominator != 1]
    return (sum(vals) == _q(q) and all(v > 0 for v in vals) and len(fracs) <= 1
            and all(v < 1 for v in fracs))


def _share(fraction, ratio):
    f = _q(fraction)
    if f.numerator != 1:
        raise ValueError("not a unit fraction")
    return [ratio, f.denominator]


def _count_parts(fraction, one_part):
    n = int(str(fraction).split("/")[0])  # as written: its numerator counts parts of the size one_part
    return _num(n * _q(one_part))


RULES = {
    "convert_by_sum": {
        "result": {
            "words": "the amount in the smaller unit: the amount times how many of the smaller unit make one of the larger",
            "run": lambda q, unit, to: _num(_q(q) * _ratio(unit, to)),
        },
        "split": {
            "words": "the amount broken into parts that add up to it: two or more whole numbers of the larger unit "
                     "and, if the amount has one, its fraction part",
            "check": lambda result, q: _split_ok(result, q),
        },
        "times": {
            "words": "for a whole number of the larger unit: the multiplication that gives it in the smaller unit, as "
                     "its two factors, that number and how many of the smaller unit make one of the larger (in either "
                     "order)",
            "run": lambda count, ratio: [count, ratio],
            "same": lambda v: sorted(v),
        },
        "repeat": {
            "words": "for a whole number of the larger unit: the addition that gives it in the smaller unit, as its "
                     "addends, how many of the smaller unit make one of the larger, once for each of the larger",
            "run": lambda count, ratio: [ratio] * count,
        },
        "share": {
            "words": "for a unit fraction of the larger unit (one part of so many equal parts): the division that "
                     "gives it in the smaller unit, as how many of the smaller unit make one of the larger, then the "
                     "number of equal parts",
            "run": _share,
        },
        "fraction_part": {
            "words": "a fraction of the larger unit in the smaller unit: that fraction of how many of the smaller unit "
                     "make one of the larger",
            "run": lambda fraction, ratio: _num(_q(fraction) * ratio),
        },
        "count_parts": {
            "words": "a fraction of the larger unit in the smaller unit, from what one of its parts (one over its "
                     "denominator) is in the smaller unit: its numerator times that",
            "run": _count_parts,
        },
    },
}
