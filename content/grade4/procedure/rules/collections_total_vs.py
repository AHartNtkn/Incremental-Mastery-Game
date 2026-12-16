"""Grade 4: collections_total_vs's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A collection is a list of [count, size] pairs; numbers are whole
numbers, fractions ("1/6") or mixed numbers ("2 1/6").
"""
from fractions import Fraction as _F


def _q(v):
    """A number as written (a whole number, "29.2", "7/12", "4 4/10", "40,203") as an exact fraction."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, (int, float)):
        return _F(v)
    parts = str(v).replace(",", "").split()
    if len(parts) == 2:
        return _F(parts[0]) + _F(parts[1])
    if len(parts) != 1:
        raise ValueError(v)
    return _F(parts[0])


def _num(q):
    """An exact number as a whole number where it is one, otherwise as a fraction or mixed number."""
    q = _F(q)
    if q.denominator == 1:
        return int(q)
    w, r = divmod(q.numerator, q.denominator)
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _k(v):
    """A number in a form that two equal numbers share, however each is written."""
    return str(_q(v))

RULES = {
    "collections_total_vs": {
        "result": {
            "words": "true if the total size (each count times its size, added up) is more than the limit, false if "
                     "not",
            "run": lambda pairs, limit: sum((_q(n) * _q(s) for n, s in pairs), _F(0)) > _q(limit),
        },
        "exceeds": {
            "words": "true if the total is more than the limit, false if not",
            "run": lambda total, limit: _q(total) > _q(limit),
        },
    },
}
