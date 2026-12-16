"""Grade 4: div_ten's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount written as counts of place-value units is a record keyed by
each unit's value ("1000" thousands, "1" ones, "0.1" tenths), the way the problems' `counts` givens are; a unit
named in words ("hundreds", "ten thousands") is written as the problems' `u` given is.
"""
from fractions import Fraction as _F

_WORDS = {"ones": 1, "tens": 10, "hundreds": 100, "thousands": 1000, "ten thousands": 10000,
          "hundred thousands": 100000, "millions": 1000000, "tenths": _F(1, 10), "hundredths": _F(1, 100),
          "thousandths": _F(1, 1000)}


def _unit(u):
    """A place-value unit's value from its name, singular or plural."""
    u = u.strip().lower()
    return _F(_WORDS[u if u.endswith("s") else u + "s"])


def _key(v):
    """A unit's value as a record key: "1000", "1", "0.1", "0.01"."""
    v = _F(v)
    if v.denominator == 1:
        return str(v.numerator)
    s = f"{float(v):.10f}".rstrip("0")
    if _F(s) != v:
        raise ValueError(f"{v} is not a place-value unit")
    return s


def _num(q):
    q = _F(q)
    return int(q) if q.denominator == 1 else q


def _total(counts):
    return sum(_F(k) * c for k, c in counts.items())


def _divisor(b):
    if b not in (10, 100, 1000):
        raise ValueError("not 10, 100 or 1,000")
    return b


def _tenth(c, u, b=10):
    """c of unit u divided by b (10, 100 or 1,000), as the same count of the unit b times as small."""
    return {_key(_unit(u) / _divisor(b)): c}


def _result(c=None, u=None, counts=None, b=10):
    if counts is not None:
        q = _total(counts) / _divisor(b)
        if q.denominator != 1:
            raise ValueError("not a multiple of the divisor")
        return int(q)
    return _tenth(c, u, b)


def _split(c):
    if not isinstance(c, dict) or len(c) != 1:
        raise ValueError("not a count of one unit")
    (k, n), = c.items()
    if n % 10:
        raise ValueError("the count is not a multiple of 10")
    return {_key(_F(k)): n // 10}


def _number(n):
    if n % 10:
        raise ValueError("not a multiple of 10")
    return n // 10


def _same(v):
    """A record with its zero counts left out (a 0 in a place adds nothing); a number as itself."""
    if isinstance(v, dict):
        return {_key(_F(k)): c for k, c in v.items() if c}
    return v


RULES = {
    "div_ten": {
        "result": {
            "words": "the amount divided by b (10 where no b is given; 10, 100 or 1,000): an amount given as counts "
                     "of place-value units gives the number it makes divided by b, written with digits; a count of "
                     "one unit gives the same count of the unit b times as small",
            "run": _result,
            "same": _same,
        },
        "move": {
            "words": "a count of one place-value unit divided by b (10 where no b is given; 10, 100 or 1,000): the "
                     "same count, moved to the place b times as small",
            "run": _tenth,
            "same": _same,
        },
        "split": {
            "words": "a count of one place-value unit that is a multiple of 10, divided by 10: shared into 10 equal "
                     "groups, one group's count of the same unit",
            "run": _split,
        },
        "number": {
            "words": "a whole number that is a multiple of 10, divided by 10: every digit moved one place to the "
                     "right, the 0 in the ones place dropped",
            "run": _number,
        },
    },
}
