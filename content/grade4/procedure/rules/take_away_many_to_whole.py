"""Grade 4: take_away_many_to_whole's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written the way the problems' givens write them. Any form
equal to the right amount is right.

The method splits one amount removed so that one part of it takes the start down to a whole number, then adds the
rest of that amount to the other amounts removed and takes the total from the whole number. Splitting, adding and
subtracting use other skills whole, so the method has no own steps: only its result. It takes only a start with a fractional part and amounts
removed one of which is more than that fractional part.
"""
import math as _math
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind.
_SIZE = {
    "length": {"mi": 63360, "yd": 36, "ft": 12, "in": 1},
    "metric length": {"km": 1000000, "m": 1000, "cm": 10, "mm": 1},
    "mass": {"kg": 1000, "g": 1},
    "weight": {"lb": 16, "oz": 1},
    "metric capacity": {"L": 1000, "mL": 1},
    "capacity": {"gal": 16, "qt": 4, "pt": 2, "c": 1},
    "time": {"week": 604800, "day": 86400, "h": 3600, "min": 60, "s": 1},
}
_KIND = {u: k for k, us in _SIZE.items() for u in us}


def _number(v):
    """The exact value of a number as the problems write it: 7, "7", "1,000", "7/8", "8 1/8", "4.50"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if isinstance(v, float):
        return _F(str(v))
    w = str(v).replace(",", "").split()
    if len(w) == 1:
        return _F(w[0])
    if len(w) == 2 and "/" in w[1] and "/" not in w[0]:
        return _F(w[0]) + _F(w[1])
    raise ValueError(v)


def _parts(v):
    """An amount with units, "2 h 48 min", as [(2, "h"), (48, "min")], every unit of one kind."""
    w = str(v).split()
    if not w or len(w) % 2 or any(u not in _KIND for u in w[1::2]):
        raise ValueError(v)
    out = [(_number(w[i]), w[i + 1]) for i in range(0, len(w), 2)]
    if len({_KIND[u] for _, u in out}) != 1:
        raise ValueError(v)
    return out


def _amount(v):
    """(size, kind): a number is (its value, None); an amount with units is (its size in the smallest unit of its
    kind, the kind)."""
    try:
        return _number(v), None
    except (ValueError, ZeroDivisionError):
        ps = _parts(v)
        return sum((n * _SIZE[_KIND[u]][u] for n, u in ps), _F(0)), _KIND[ps[0][1]]


def _units_of(vs):
    """The units the amounts are written in, larger first."""
    us = set()
    for v in vs:
        try:
            us |= {u for _, u in _parts(v)}
        except ValueError:
            pass
    return sorted(us, key=lambda u: _SIZE[_KIND[u]][u], reverse=True)


def _size_of(result, given):
    """The size of a result: an amount with units as itself; a plain number, where the givens have units, as a count
    of the smallest unit they are written in."""
    us = _units_of(given)
    if us and not isinstance(result, bool) and isinstance(result, (int, float)):
        return _number(result) * _SIZE[_KIND[us[-1]]][us[-1]], _KIND[us[-1]]
    return _amount(result)


def _left(result, x, ys):
    """result is what remains of x after every amount in ys is taken away, or how far short x falls, in any form
    equal to it."""
    sizes = [_amount(v) for v in [x, *ys]]
    if len({k for _, k in sizes}) != 1:
        raise ValueError("amounts of different kinds")
    want = abs(sizes[0][0] - sum(s for s, _ in sizes[1:]))
    got, kind = _size_of(result, [x, *ys])
    return kind == sizes[0][1] and got == want



def _takes(x, ys):
    """x has a fractional part, and some amount in ys is more than it, so a part of that amount takes x to a whole."""
    try:
        s = _number(x)
        f = s - _math.floor(s)
        return f > 0 and any(_number(y) > f for y in ys)
    except (ValueError, ZeroDivisionError):
        return False



RULES = {
    "take_away_many_to_whole": {
        "result": {
            "words": "what remains of the starting amount x after every amount in ys is taken away, or, where they come to more than x, how far short x falls; in any form equal to it",
            "check": _left,
            "takes": _takes,
        },
    },
}
