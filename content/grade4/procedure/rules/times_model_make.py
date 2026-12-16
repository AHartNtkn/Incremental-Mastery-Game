"""Grade 4: times_model_make's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the givens write them: whole numbers as
numbers, fractions "2/3", mixed numbers "4 2/3". A picture of groups is the list of the groups, each the amount it
shows; a line or tape cut into equal parts is a record {"wholes": how many wholes, "parts": parts in each whole};
a tape of unit fractions is the list of its units.
"""
import math as _math
from fractions import Fraction as _F


def _val(v):
    """The exact value of a number written the way the givens write it: a whole number, "7/12" or "4 4/10"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if not isinstance(v, str):
        raise ValueError(v)
    parts = v.replace(",", "").split()
    if len(parts) == 2:
        return _F(int(parts[0])) + _val(parts[1])
    if len(parts) != 1:
        raise ValueError(v)
    if "/" in parts[0]:
        n, d = parts[0].split("/")
        return _F(int(n), int(d))
    return _F(int(parts[0]))


def _write(q, d=None):
    """An exact number written the way the givens write it: a whole number where it is one, else a mixed number or
    a fraction, with denominator d where one is named."""
    if q.denominator == 1:
        return int(q)
    d = d or q.denominator
    w, r = divmod(q * d, d)
    if r.denominator != 1:
        raise ValueError("not a whole number of that unit")
    return f"{r.numerator}/{d}" if w == 0 else f"{int(w)} {r.numerator}/{d}"


def _same_value(v):
    """Numbers equal in value are equal (the skill asks for no particular form)."""
    return str(_val(v))


def _expr(expr):
    """A multiplication "k × x" written the way the givens write it: [k, x]."""
    k, x = (t.strip() for t in expr.split("×"))
    return int(k), x


def _den(x):
    return int(x.split("/")[1]) if "/" in x else 1


def _groups(expr):
    k, x = _expr(expr)
    return [x] * k


def _cut(expr):
    k, x = _expr(expr)
    return {"wholes": max(1, _math.ceil(k * _val(x))), "parts": _den(x)}


def _units(expr):
    k, x = _expr(expr)
    if " " in x:
        raise ValueError("a mixed number isn't a whole number of one unit fraction")
    n = k * _val(x) * _den(x)
    return [f"1/{_den(x)}"] * int(n)


RULES = {
    "times_model_make": {
        "result": {
            "words": "a picture of k groups of the amount: k groups, each showing the amount",
            "run": _groups,
            "same": lambda v: sorted(_same_value(x) for x in v),
        },
        "cut": {
            "words": "a number line or tape of as many wholes as hold k times the amount, each whole cut into as "
                     "many equal parts as the amount's denominator",
            "run": _cut,
        },
        "units": {
            "words": "k times a fraction as unit fractions: a tape of k times the numerator units, each the unit "
                     "fraction of its denominator",
            "run": _units,
        },
        "group": {
            "words": "the parts of a line or tape marked off as k groups, each showing the amount",
            "run": _groups,
            "same": lambda v: sorted(_same_value(x) for x in v),
        },
    },
}
