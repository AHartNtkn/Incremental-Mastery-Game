"""Grade 4: convert_compound_compensate's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The amount is written in two units, larger first, as the problems'
givens write it ("13 qt 1 pt"); an amount in a known unit is a number.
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


def _parts(q):
    """'13 qt 1 pt' as [(13, 'qt'), (1, 'pt')]."""
    w = str(q).replace(",", "").split()
    if len(w) % 2 or not w:
        raise ValueError(q)
    return [(_q(w[i]), w[i + 1]) for i in range(0, len(w), 2)]


def _complete(q, more, ratio):
    (big, bu), (small, su) = _parts(q)
    whole, left = divmod(small + _q(more), _q(ratio))
    return _num(big + whole) if left == 0 else f"{_num(big + whole)} {bu} {_num(left)} {su}"


def _in(q, to):
    return _num(sum(n * _ratio(u, to) for n, u in _parts(q)))


RULES = {
    "convert_compound_compensate": {
        "result": {
            "words": "the amount in the smaller unit alone: each of its parts in that unit, added",
            "run": _in,
        },
        "complete": {
            "words": "the amount with more of the smaller unit added to its smaller part, written again in the "
                     "larger unit: a number of the larger unit where the smaller part makes whole ones, else the "
                     "larger and smaller parts",
            "run": _complete,
        },
    },
}
