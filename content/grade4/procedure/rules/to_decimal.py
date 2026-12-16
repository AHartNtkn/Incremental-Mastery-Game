"""Grade 4: to_decimal's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: whole numbers as
numbers; fractions, mixed numbers and decimals as strings ("25/100", "1 22/100", "0.25"); counts of place-value
units as a record keyed by each unit's value, {"1": 2, "0.1": 5}. Where a step works on several things that together
make one number (a whole number and a record of counts), they are a list.

A decimal is right by its value: "0.40" and "0.4" are the same decimal (the skill writes as many places as the
denominator's power of ten, but a learner who drops a final zero has written the same number).
"""
import re
from fractions import Fraction as _F

_UNITS = {"1000", "100", "10", "1", "0.1", "0.01", "0.001"}


def _val(v):
    """The exact value of a whole number, fraction, mixed number or decimal, of a record of counts of place-value
    units, or of a list of these that together make one number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if isinstance(v, dict):
        if not v or any(k not in _UNITS or isinstance(c, bool) or not isinstance(c, int) or c < 0
                        for k, c in v.items()):
            raise ValueError(v)
        return sum((_F(k) * c for k, c in v.items()), _F(0))
    if isinstance(v, list):
        if not v:
            raise ValueError(v)
        return sum((_val(p) for p in v), _F(0))
    if not isinstance(v, str):
        raise ValueError(v)
    s = v.strip().replace(",", "")
    m = re.fullmatch(r"(?:(\d+)\s+)?(\d+)/(\d+)", s)
    if m:
        return int(m[1] or 0) + _F(int(m[2]), int(m[3]))
    if re.fullmatch(r"\d+(\.\d+)?", s):
        return _F(s)
    raise ValueError(v)


def _places_of_den(d):
    """How many decimal places a denominator that is a power of ten stands for."""
    p = 0
    while d % 10 == 0:
        d //= 10
        p += 1
    if d != 1:
        raise ValueError("not a denominator of tenths, hundredths and so on")
    return p


def _places(v):
    """The places the decimal for v is written with: as many as its denominator's power of ten, or, for counts of
    place-value units, as many as its smallest unit's."""
    if isinstance(v, int):
        return 0
    if isinstance(v, dict):
        return max(_places_of_den(_F(k).denominator) for k in v)
    if isinstance(v, list):
        return max(_places(p) for p in v)
    m = re.fullmatch(r"(?:\d+\s+)?\d+/(\d+)", v.strip())
    if m:
        return _places_of_den(int(m[1]))
    if "." in v:
        return len(v.strip().split(".")[1])
    return 0


def _dec(q, places):
    n = q * 10 ** places
    if n.denominator != 1:
        raise ValueError(q)
    s = str(int(n)).rjust(places + 1, "0")
    return s if places == 0 else s[:-places] + "." + s[-places:]


def _to_decimal(x):
    return _dec(_val(x), _places(x))


def _is_counts(r):
    try:
        return isinstance(r, dict) and _val(r) >= 0
    except ValueError:
        return False


def _fraction(x):
    """(numerator, denominator) of a fraction as written."""
    m = re.fullmatch(r"(\d+)/(\d+)", str(x).strip())
    if not m:
        raise ValueError(x)
    return int(m[1]), int(m[2])


def _marks(x):
    _, d = _fraction(x)
    p = _places_of_den(d)
    return [_dec(_F(k, d), p) for k in range(1, d + 1)]


def _read_mark(x, marks):
    n, d = _fraction(x)
    if len(marks) != d or not 1 <= n <= d:
        raise ValueError("marks")
    return marks[n - 1]


def _unit(x):
    _, d = _fraction(x)
    return _dec(_F(1, d), _places_of_den(d))


def _times_unit(x, unit):
    n, d = _fraction(x)
    if _val(unit) != _F(1, d):
        raise ValueError("not the fraction's unit")
    return _dec(n * _val(unit), _places(unit))


def _is_decimal_text(v):
    return (isinstance(v, int) and not isinstance(v, bool)) or (
        isinstance(v, str) and re.fullmatch(r"\d+(\.\d+)?", v.strip()) is not None)


def _same_decimal(v):
    """A number written as a decimal (or a whole number), by its value; anything else as it is."""
    return ["decimal", str(_val(v))] if _is_decimal_text(v) else ["other", v]


RULES = {
    "to_decimal": {
        "result": {
            "words": "the number written as a decimal: its whole part before the point, then its tenths and "
                     "hundredths in their places after it, as many places as the denominator's power of ten",
            "run": _to_decimal,
            "same": _same_decimal,
        },
        "counts": {
            "words": "the number (or the parts that together make it) as counts of place-value units, ones, tenths, "
                     "hundredths and so on, whose values add to it; any such counts are right",
            "check": lambda result, x: _is_counts(result) and _val(result) == _val(x),
        },
        "write": {
            "words": "counts of place-value units (or several such parts together) written as one decimal: each "
                     "count's value added, written with as many places as the smallest unit",
            "run": lambda counts: _dec(_val(counts), _places(counts)),
            "same": _same_decimal,
        },
        "marks": {
            "words": "the labels of a number line from 0 to 1 cut into as many equal parts as the fraction's "
                     "denominator: each mark, counting on by one part, written as a decimal",
            "run": _marks,
            "same": lambda v: [_same_decimal(m) for m in v],
        },
        "read_mark": {
            "words": "the label of the mark as many parts from 0 as the fraction's numerator",
            "run": _read_mark,
            "same": _same_decimal,
        },
        "unit": {
            "words": "one part of the fraction's denominator (one tenth or one hundredth) written as a decimal",
            "run": _unit,
            "same": _same_decimal,
        },
        "times_unit": {
            "words": "the fraction written as a decimal from its unit's decimal: the numerator's count of that "
                     "unit, written in the unit's place",
            "run": _times_unit,
            "same": _same_decimal,
        },
    },
}
