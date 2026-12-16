"""Grade 4: greatest_least's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the givens write them: whole numbers,
decimals ("1.64"), fractions ("94/100") and mixed numbers ("1 6/10"); a number picked out is written as the problem
writes it. A place is named by its unit, plural ("hundreds", "tenths").
"""
import re as _re
from fractions import Fraction as _F

def _num(v):
    """An exact number from a value written the way the givens write numbers: a whole number, "1,769", "3/4",
    "3 1/2" or "1.64"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if not isinstance(v, str):
        raise ValueError(v)
    s = v.strip().replace(",", "")
    m = _re.fullmatch(r"(\d+) (\d+)/(\d+)", s)
    if m:
        return int(m[1]) + _F(int(m[2]), int(m[3]))
    if _re.fullmatch(r"\d+/\d+|\d+(\.\d+)?|\.\d+", s):
        return _F(s)
    raise ValueError(v)


def _out(q):
    """An exact number as a whole number where it is one, else as a fraction "a/b"."""
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"

_PLACES = {6: "millions", 5: "hundred thousands", 4: "ten thousands", 3: "thousands", 2: "hundreds", 1: "tens",
           0: "ones", -1: "tenths", -2: "hundredths", -3: "thousandths"}


def _digit(q, k):
    """The digit of the number q in the place worth 10 to the power k."""
    return int(q / _F(10) ** k) % 10


def _first_difference(xs):
    """The largest place where the numbers' digits are not all the same."""
    qs = [_num(x) for x in xs]
    if len(qs) < 2 or len(set(qs)) < 2:
        raise ValueError("no place where the numbers differ")
    for k in range(max(_PLACES), min(_PLACES) - 1, -1):
        if len({_digit(q, k) for q in qs}) > 1:
            return k
    raise ValueError("the numbers differ past the places named")


def _set_aside(xs):
    k = _first_difference(xs)
    least = min(_digit(_num(x), k) for x in xs)
    return [x for x in xs if _digit(_num(x), k) != least]


def _pick(result, xs, which):
    if which not in ("greatest", "least"):
        raise ValueError(which)
    qs = [_num(x) for x in xs]
    want = max(qs) if which == "greatest" else min(qs)
    return any(result == x and q == want for x, q in zip(xs, qs))


RULES = {
    "greatest_least": {
        "result": {
            "words": "the greatest (or least) of the numbers, as the problem writes it",
            "check": _pick,
        },
        "place": {
            "words": "the place to compare the numbers at: the largest place where their digits are not all the "
                     "same",
            "run": lambda xs: _PLACES[_first_difference(xs)],
        },
        "set_aside": {
            "words": "the numbers still in the running: all but those whose digit is least at the largest place "
                     "where the numbers' digits differ",
            "run": _set_aside,
            "same": lambda v: sorted(str(x) for x in v),
        },
        "pick": {
            "words": "the greatest (or least) of the numbers, as the problem writes it",
            "check": _pick,
        },
    },
}
