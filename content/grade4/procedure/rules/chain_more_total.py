"""Grade 4: chain_more_total's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written as the problems write them: decimals as strings
("29.2"), mixed numbers "31 9/100"; any form equal to the right number is right.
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
    "chain_more_total": {
        "result": {
            "words": "the first amount, the second (the first and d1 more) and the third (the second and d2 more) "
                     "added together",
            "run": lambda a, d1, d2: _num(3 * _q(a) + 2 * _q(d1) + _q(d2)),
            "same": _k,
        },
        "regroup": {
            "words": "the total rewritten as three times the first amount and, added to that, the extras: d1 for "
                     "the second, and d1 and d2 for the third",
            "run": lambda a, d1, d2: {"times": 3, "each": a, "more": [d1, d1, d2]},
            "same": lambda v: [v["times"], _k(v["each"]), sorted(_k(x) for x in v["more"])],
        },
    },
}
