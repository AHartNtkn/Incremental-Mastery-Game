"""Grade 4: square_side_from_perimeter_by_divide's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A length with its unit is written as given ("0.48 m"); a length in the
unit the problem asks for, or with no unit, is a plain number. The skill's own step sets up the division for a later
step: [the perimeter, 4], the values that division works on.
"""
import re as _re
from fractions import Fraction as _F

# each unit's size in a common unit of its kind (inches; millimetres)
_SIZE = {"in": (_F(1), "us"), "ft": (_F(12), "us"), "yd": (_F(36), "us"), "mi": (_F(63360), "us"),
         "mm": (_F(1), "si"), "cm": (_F(10), "si"), "m": (_F(1000), "si"), "km": (_F(1000000), "si")}


def _num(q):
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _length(p):
    """(size in the common unit, kind) of a length written with its units."""
    parts = _re.findall(r"([\d.,/]+)\s*([a-z]+)", p)
    if not parts or _re.sub(r"[\d.,/]+\s*[a-z]+", "", p).strip():
        raise ValueError(p)
    kinds = {_SIZE[u][1] for _, u in parts}
    if len(kinds) != 1:
        raise ValueError(p)
    return sum(_F(n.replace(",", "")) * _SIZE[u][0] for n, u in parts), kinds.pop()


def _side(p=None, to=None, P=None):
    if P is not None:
        return _num(_F(P) / 4)
    size, kind = _length(p)
    if _SIZE[to][1] != kind:
        raise ValueError(to)
    return _num(size / _SIZE[to][0] / 4)


RULES = {
    "square_side_from_perimeter_by_divide": {
        "result": {
            "words": "the length of one side of the square: its perimeter, in the unit asked for, divided by 4",
            "run": _side,
        },
        "setup": {
            "words": "a square's four sides are equal, so its perimeter is 4 times a side: the perimeter and 4, the "
                     "values the division that gives a side works on",
            "run": lambda p=None, P=None: [P if p is None else p, 4],
        },
    },
}
