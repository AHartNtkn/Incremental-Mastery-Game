"""Grade 4: perimeter_of_kind's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A length is a whole number, or an amount with units as the givens
write it ("13 ft 9 in"); an amount in two units is written in the larger unit and the smaller, the smaller less than
one of the larger. A multiplication set up for a later step is written as what it works on: [n, the side] for n
times the side; [[n, a part], [n, a part]] for n times each part of an amount in two units.
"""
import re as _re
from fractions import Fraction as _F

# Each length unit's size in the smallest unit of its system, so one unit's size over another's is how many of the
# second make one of the first.
_SIZE = {"mm": (1, "m"), "cm": (10, "m"), "m": (1000, "m"), "km": (1000000, "m"),
         "in": (1, "c"), "ft": (12, "c"), "yd": (36, "c"), "mi": (63360, "c")}

# How many equal sides each named kind of shape with all sides equal has.
_SIDES = {"triangle": 3, "square": 4, "rhombus": 4, "quadrilateral": 4, "pentagon": 5, "hexagon": 6,
          "heptagon": 7, "septagon": 7, "octagon": 8, "nonagon": 9, "decagon": 10, "hendecagon": 11,
          "dodecagon": 12}
_EQUAL = {"regular", "equilateral"}


def _sides(shape):
    words = shape.strip().lower().split() if isinstance(shape, str) else []
    if not words or words[-1] not in _SIDES:
        raise ValueError(shape)
    if words[-1] not in ("square", "rhombus") and not (set(words[:-1]) & _EQUAL):
        raise ValueError("not a shape whose sides are all equal")
    return _SIDES[words[-1]]


def _parts(v):
    """[(number, unit)] of a whole number (unit "") or of an amount written "5 ft 10 in"."""
    if isinstance(v, int) and not isinstance(v, bool):
        return [(_F(v), "")]
    if not isinstance(v, str):
        raise ValueError(v)
    found = _re.findall(r"([\d,]+)\s*([A-Za-z]+)", v)
    if not found or _re.sub(r"[\d,]+\s*[A-Za-z]+", "", v).strip():
        raise ValueError(v)
    out = []
    for num, unit in found:
        if unit not in _SIZE:
            raise ValueError(unit)
        out.append((_F(int(num.replace(",", ""))), unit))
    if len({_SIZE[u][1] for _, u in out}) != 1:
        raise ValueError("units of different systems")
    return out


def _amount(v):
    """(the amount in its smallest unit, [the units named, largest first]) of a length."""
    ps = _parts(v)
    if ps[0][1] == "":
        return ps[0][0], []
    units = sorted({u for _, u in ps}, key=lambda u: -_SIZE[u][0])
    return sum(q * _SIZE[u][0] for q, u in ps), units


def _write(total, units):
    if not units:
        return int(total) if total.denominator == 1 else f"{total.numerator}/{total.denominator}"
    small = _SIZE[units[-1]][0]
    if len(units) == 1:
        return f"{_out(total / small)} {units[0]}"
    big = _SIZE[units[0]][0]
    whole, rest = divmod(total, big)
    return f"{int(whole)} {units[0]} {_out(rest / small)} {units[-1]}"


def _out(q):
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _same(v):
    total, units = _amount(v)
    return [str(total), _SIZE[units[-1]][1] if units else ""]


def _n(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError(n)
    return n


def _times(n, side):
    _amount(side)
    return [_n(n), side]


def _split(n, side):
    ps = _parts(side)
    if len(ps) < 2:
        raise ValueError("not an amount in two units")
    return [[_n(n), f"{_out(q)} {u}"] for q, u in ps]


def _add(a, b):
    ta, ua = _amount(a)
    tb, ub = _amount(b)
    units = sorted(set(ua) | set(ub), key=lambda u: -_SIZE[u][0])
    if bool(ua) != bool(ub):
        raise ValueError("a length with units and one without")
    return _write(ta + tb, units)


RULES = {
    "perimeter_of_kind": {
        "result": {
            "words": "the perimeter: the side's length times the number of sides the kind of shape has, all of them "
                     "equal (an amount in two units written in the larger unit and the smaller, the smaller less "
                     "than one of the larger)",
            "run": lambda shape, side: _write(_sides(shape) * _amount(side)[0], _amount(side)[1]),
            "same": _same,
        },
        "sides": {
            "words": "how many sides the kind of shape has (all of them equal)",
            "run": _sides,
        },
        "times_sides": {
            "words": "the perimeter set up as the number of sides the kind of shape has times the side: [the number "
                     "of sides, the side]",
            "run": lambda shape, side: _times(_sides(shape), side),
        },
        "times": {
            "words": "the perimeter set up as the number of sides times the side: [the number of sides, the side]",
            "run": _times,
        },
        "split": {
            "words": "n times an amount in two units, set up as n times each unit's part: [[n, the larger unit's "
                     "part], [n, the smaller unit's part]]",
            "run": _split,
        },
        "add": {
            "words": "two lengths added, written in the larger unit and the smaller, the smaller less than one of "
                     "the larger",
            "run": _add,
            "same": _same,
        },
    },
}
