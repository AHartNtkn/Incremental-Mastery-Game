"""Grade 4: data_range's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Measurements are fractions "5/8" and mixed numbers "4 1/8" as written
(whole numbers as numbers). Where a step picks measurements out of the data, it writes them as the data does; equal
numbers written differently ("4 1/4" and "4 2/8") are the same answer, and a list of picked measurements is in any
order.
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
    """A number as a whole number, a fraction less than 1, or a mixed number."""
    if q.denominator == 1:
        return int(q)
    w, r = divmod(q.numerator, q.denominator)
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _form(v):
    return str(_value(v))


def _forms(vs):
    return sorted(_form(v) for v in vs)


def _wholes(data):
    return [(_value(x).numerator // _value(x).denominator, x) for x in data]


def _greatest_whole(data):
    ws = _wholes(data)
    top = max(w for w, _ in ws)
    return [x for w, x in ws if w == top]


def _least_whole(data):
    ws = _wholes(data)
    low = min(w for w, _ in ws)
    return [x for w, x in ws if w == low]


RULES = {
    "data_range": {
        "result": {
            "words": "the greatest measurement minus the least, in any form of that number",
            "run": lambda data: _mixed(max(map(_value, data)) - min(map(_value, data))),
            "same": _form,
        },
        "greatest_whole": {
            "words": "the measurements with the greatest whole-number part (the whole number not more than the "
                     "measurement), as the data writes them",
            "run": _greatest_whole,
            "same": _forms,
        },
        "least_whole": {
            "words": "the measurements with the least whole-number part (the whole number not more than the "
                     "measurement), as the data writes them",
            "run": _least_whole,
            "same": _forms,
        },
        "greatest_of": {
            "words": "the greatest of the measurements picked out, as the data writes it",
            "run": lambda candidates: max(candidates, key=_value),
            "same": _form,
        },
        "least_of": {
            "words": "the least of the measurements picked out, as the data writes it",
            "run": lambda candidates: min(candidates, key=_value),
            "same": _form,
        },
        "setup": {
            "words": "the subtraction that gives the range: [the greatest measurement, the least measurement]",
            "run": lambda greatest, least: [greatest, least],
            "same": lambda v: [_form(x) for x in v],
        },
    },
}
