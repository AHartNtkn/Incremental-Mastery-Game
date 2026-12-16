"""Grade 4: frac_estimate_difference's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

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


def _halves(x):
    """Every whole or half nearest x: one, or the two either side where x is exactly between them."""
    q = 2 * _q(x)
    lo, hi = _F(math.floor(q), 2), _F(math.ceil(q), 2)
    if lo == hi or q - math.floor(q) != _F(1, 2):
        return {_round_half(x)}
    return {lo, hi}


def _round_check(result, x):
    return _q(result) in _halves(x)


def _result_check(result, x, y):
    return _q(result) in {a - b for a in _halves(x) for b in _halves(y)}


def _unit(x, y, x_whole, y_whole):
    """Halves where rounding to wholes moved x and y opposite ways (the estimate drifts from the difference)."""
    dx, dy = _q(x_whole) - _q(x), _q(y_whole) - _q(y)
    if _q(x_whole) != _round_whole(x) or _q(y_whole) != _round_whole(y):
        raise ValueError("not the numbers rounded to wholes")
    return "halves" if dx * dy < 0 else "wholes"


def _value(v):
    """A number in a form in which equal numbers are equal."""
    return str(_q(v))


def _round_whole(x):
    return math.floor(_q(x) + _F(1, 2))


def _rename(n):
    """A whole number with one of its wholes written as two halves, ready to take a half from."""
    q = _q(n)
    if q.denominator != 1 or q < 1:
        raise ValueError(n)
    return f"{int(q) - 1} 2/2"


def _halfway(x):
    """The point halfway between the whole or half just below x and the one just above it."""
    q = _q(x)
    low = _F(math.floor(2 * q), 2)
    if low == q:
        raise ValueError("x is itself a whole or a half")
    return _fmt(low + _F(1, 4))


RULES = {
    "frac_estimate_difference": {
        "result": {
            "words": "each number rounded to the nearest whole or half (a number exactly between two of them, a "
                     "whole and a quarter or three quarters, to either), and the second rounded number taken from "
                     "the first",
            "check": _result_check,
        },
        "round": {
            "words": "the number rounded to the nearest whole or half: its fraction part below a quarter rounds "
                     "down to the whole, above a quarter and below three quarters to the half, above three quarters "
                     "up to the next whole; exactly a quarter or three quarters is as near the one as the other and "
                     "rounds to either",
            "check": _round_check,
        },
        "round_whole": {
            "words": "the number rounded to the nearest whole: its fraction part below a half rounds down, from a "
                     "half up rounds up",
            "run": _round_whole,
            "same": _value,
        },
        "unit": {
            "words": "whether to estimate with halves or wholes, from the numbers and the numbers rounded to the "
                     "nearest whole: halves where rounding to wholes moved one number up and the other down (so the "
                     "estimate moves away from the difference), wholes otherwise",
            "run": _unit,
        },
        "rename": {
            "words": "a whole number written as one whole fewer and that whole as two halves, so that a half can "
                     "be taken from it",
            "run": _rename,
        },
        "halfway": {
            "words": "the point halfway between the whole or half just below the number and the whole or half just "
                     "above it",
            "run": _halfway,
            "same": _value,
        },
    },
}
