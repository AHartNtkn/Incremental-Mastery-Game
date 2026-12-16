"""Grade 4: fits_under's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Values are written the way the problems' givens are: decimals "0.63" as written, fractions "7/10", whole numbers
as numbers; true/false as booleans. The room left under the limit (limit minus a) and comparing an amount with it
are other skills used whole; the method's own steps are telling whether one amount fits in the room left, and
gathering the amounts that fit.
"""
from fractions import Fraction as _F


def _value(v):
    """The exact value of a whole number, a decimal "0.63", a fraction "7/10" or a mixed number "1 3/10"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    w, _, f = v.strip().rpartition(" ")
    return int(w or 0) + _F(f)


def _same_amounts(v):
    return sorted(str(_value(x)) for x in v)


def _collect(amounts, fits):
    if len(amounts) != len(fits) or not all(isinstance(f, bool) for f in fits):
        raise ValueError("one true/false per amount")
    return [x for x, f in zip(amounts, fits) if f]


RULES = {
    "fits_under": {
        "result": {
            "words": "every amount in the list that, added to a, makes at most the limit, as written in the list",
            "run": lambda a, limit, xs: [x for x in xs if _value(a) + _value(x) <= _value(limit)],
            "same": _same_amounts,
        },
        "fits": {
            "words": "whether the amount fits in the room left: true if it is at most the room left, false if it is "
                     "more",
            "run": lambda x, room: _value(x) <= _value(room),
        },
        "collect": {
            "words": "the amounts found to fit, each as written",
            "run": _collect,
            "same": _same_amounts,
        },
    },
}
