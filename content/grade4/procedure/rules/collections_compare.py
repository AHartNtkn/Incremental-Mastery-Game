"""Grade 4: collections_compare's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A collection is a list of [count, size] pairs; sizes are fractions
("1/8") or whole numbers, totals any form equal to them. Which collection is greater is written "a", "b" or "equal".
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


def _total(pairs):
    return sum((_q(n) * _q(s) for n, s in pairs), _F(0))


def _pick(x, y):
    return "a" if x > y else "b" if y > x else "equal"


RULES = {
    "collections_compare": {
        "result": {
            "words": "which collection's total size (each count times its size, added up) is greater: \"a\" or "
                     "\"b\", or \"equal\"",
            "run": lambda a, b: _pick(_total(a), _total(b)),
        },
        "pick": {
            "words": "which of the two collections' totals is greater: \"a\" or \"b\", or \"equal\"",
            "run": lambda a, b: _pick(_q(a), _q(b)),
        },
    },
}
