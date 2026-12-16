"""Grade 4: div_fact_remainder's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount of one place-value unit is written the way the problems'
givens write counts of units: a record {unit's value: count}, such as {"100": 36} for 36 hundreds. A plain number is
a count of ones.
"""
import re as _re
from fractions import Fraction as _F

_UNITS = {"one": 1, "ten": 10, "hundred": 100, "thousand": 1000, "ten thousand": 10000,
          "hundred thousand": 100000, "tenth": _F(1, 10), "hundredth": _F(1, 100)}


def _amount(v):
    """(count, unit) of an amount of one unit: a number (ones), {unit: count}, or "<count> <unit name>"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v, _F(1)
    if isinstance(v, dict) and len(v) == 1:
        (u, c), = v.items()
        return c, _F(u)
    if isinstance(v, str):
        m = _re.fullmatch(r"\s*([\d,]+)\s+([a-z ]+?)s?\s*", v)
        if m and m.group(2) in _UNITS:
            return int(m.group(1).replace(",", "")), _F(_UNITS[m.group(2)])
    raise ValueError(v)


def _value(v):
    c, u = _amount(v)
    return c * u


def _like(c, unit_of):
    """count c in the unit, written the way unit_of is written."""
    if isinstance(unit_of, dict):
        (u, _), = unit_of.items()
        return {u: c}
    return c


def _result_check(result, a, b):
    c, u = _amount(a)
    q, r = c // b, c % b
    if isinstance(result, list):
        return len(result) == 2 and _value(result[0]) == q * u and _value(result[1]) == r * u
    return _value(result) == q * u


RULES = {
    "div_fact_remainder": {
        "result": {
            "words": "the quotient and what is left: the greatest count of a's unit that, times b, is at most a, and "
                     "a less that many times b, in the same unit; a step that gives only the quotient gives the first "
                     "of these",
            "check": _result_check,
        },
        "quotient": {
            "words": "the greatest count of c's unit that, times b, is at most c, in the same unit",
            "run": lambda c, b: _like(_amount(c)[0] // b, c),
            "same": lambda v: str(_value(v)),
        },
    },
}
