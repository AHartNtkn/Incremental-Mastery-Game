"""Grade 4: digit_value_ratio's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount of one place-value unit is written the way the problems'
givens write counts of units: {unit's value: count}, such as {"10": 5} for 5 tens; a plain number is a count of ones.
A ratio that isn't whole is written as a fraction string, "1/10".
"""
from fractions import Fraction as _F


def _places_of(n, g):
    s = str(n)
    return [10 ** (len(s) - 1 - i) for i, ch in enumerate(s) if ch == str(g)]


def _value(v):
    if isinstance(v, dict) and len(v) == 1:
        (u, c), = v.items()
        return _F(u) * c
    if isinstance(v, int) and not isinstance(v, bool):
        return _F(v)
    raise ValueError(v)


def _write(q):
    return q.numerator if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _amount_check(result, n, g):
    if not (isinstance(result, dict) and len(result) == 1):
        return False
    (u, c), = result.items()
    return c == g and u.isdigit() and int(u) in _places_of(n, g)


def _result(a, b, g):
    (pa,), (pb,) = _places_of(a, g), _places_of(b, g)
    return _write(_F(pb, pa))


RULES = {
    "digit_value_ratio": {
        "result": {
            "words": "how many times the value of g in b is the value of g in a: the place value where it stands in "
                     "b divided by the place value where it stands in a",
            "run": _result,
        },
        "digit_amount": {
            "words": "the place where g stands in n, written as g of that place's unit",
            "check": _amount_check,
        },
        "times": {
            "words": "how many times the first amount the second is: the second's value divided by the first's",
            "run": lambda a, b: _write(_value(b) / _value(a)),
        },
    },
}
