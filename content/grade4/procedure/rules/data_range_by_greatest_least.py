"""Grade 4: data_range_by_greatest_least's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Measurements are fractions "5/8" and mixed numbers "4 1/8" as written,
whole numbers as numbers.
"""
from fractions import Fraction as _F


def _value(v):
    if isinstance(v, bool):
        raise ValueError("not a number")
    if isinstance(v, int):
        return _F(v)
    s = str(v).strip()
    if " " in s:
        w, f = s.split()
        return int(w) + _F(f)
    return _F(s)


def _mixed(q):
    if q.denominator == 1:
        return int(q)
    w, r = divmod(q.numerator, q.denominator)
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _form(v):
    return str(_value(v))


def _subtract(greatest, least):
    d = _value(greatest) - _value(least)
    if d < 0:
        raise ValueError("the greatest is less than the least")
    return _mixed(d)


RULES = {
    "data_range_by_greatest_least": {
        "result": {
            "words": "the greatest measurement minus the least, in any form of that number",
            "run": lambda data: _mixed(max(map(_value, data)) - min(map(_value, data))),
            "same": _form,
        },
        "subtract": {
            "words": "the greatest measurement minus the least, in any form of that number",
            "run": _subtract,
            "same": _form,
        },
    },
}
