"""Grade 4: frac_estimate_sum's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", a mixed number "w n/d", a whole number as
a number. An estimate or a rounded number may be written in any form equal to it ("64/8" and 8 are the same).
"""
import math
import re
from fractions import Fraction as _F


def _q(v):
    """A whole number, fraction "n/d", mixed number "w n/d", or a sum of them "a + b", as an exact number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    total = _F(0)
    for t in str(v).split("+"):
        s = t.strip()
        m = re.fullmatch(r"(\d+)(?:\s+(\d+)/(\d+))?", s) or re.fullmatch(r"()(\d+)/(\d+)", s)
        if not m:
            raise ValueError(v)
        w, n, d = m.groups()
        if n is None:
            total += int(w)
            continue
        if int(d) == 0:
            raise ValueError(v)
        total += (int(w) if w else 0) + _F(int(n), int(d))
    return total


def _fmt(q):
    """An exact number as a whole number, a fraction "n/d" below 1, or a mixed number "w n/d", in lowest terms."""
    w, r = divmod(q, 1)
    w = int(w)
    if r == 0:
        return w
    return f"{r.numerator}/{r.denominator}" if w == 0 else f"{w} {r.numerator}/{r.denominator}"


def _round_half(x):
    """x to the nearest whole or half; a number exactly between two of them goes to the greater."""
    return _F(math.floor(2 * _q(x) + _F(1, 2)), 2)


def _value(v):
    """A number in a form in which equal numbers are equal."""
    return str(_q(v))


def _bracket(x):
    """The whole or half just below x and the one just above it."""
    q = _q(x)
    low = _F(math.floor(2 * q), 2)
    if low == q:
        raise ValueError("x is itself a whole or a half")
    return [_fmt(low), _fmt(low + _F(1, 2))]


def _halfway(low, high):
    a, b = _q(low), _q(high)
    if b - a != _F(1, 2) or (2 * a).denominator != 1:
        raise ValueError("not a whole and the half next to it")
    return _fmt((a + b) / 2)


def _pick(bracket, halfway, compared):
    """The end of the bracket the number is nearer, from how it compares with the halfway point."""
    low, high = bracket
    if _q(halfway) != (_q(low) + _q(high)) / 2 or compared not in ("<", "=", ">"):
        raise ValueError("not the bracket's halfway point")
    return high if compared in (">", "=") else low


RULES = {
    "frac_estimate_sum": {
        "result": {
            "words": "each number rounded to the nearest whole or half (a number exactly between two of them rounds "
                     "up), and the rounded numbers added",
            "run": lambda x, y: _fmt(_round_half(x) + _round_half(y)),
            "same": _value,
        },
        "round": {
            "words": "the number rounded to the nearest whole or half: its fraction part below a quarter rounds "
                     "down to the whole, from a quarter up to below three quarters rounds to the half, from three "
                     "quarters up rounds up to the next whole",
            "run": lambda x: _fmt(_round_half(x)),
            "same": _value,
        },
        "bracket": {
            "words": "the whole or half just below the number and the whole or half just above it",
            "run": _bracket,
            "same": lambda v: [_value(e) for e in v],
        },
        "halfway": {
            "words": "the point halfway between a whole and the half next to it",
            "run": _halfway,
            "same": _value,
        },
        "pick": {
            "words": "of the whole and half on either side of the number, the upper one if the number is at or past "
                     "the halfway point between them, the lower one if it is before it",
            "run": _pick,
            "same": _value,
        },
    },
}
