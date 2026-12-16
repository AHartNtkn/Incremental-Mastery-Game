"""Grade 4: count_unit_in's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Fractions are text "6/8", mixed numbers "2 1/4", an amount given as a
product "2 × 3/4". How many of a unit fraction 1/d make an amount is written as the fraction with denominator d
whose numerator is that count ("6/8": six eighths), so equal fractions in other units are not the same answer.

Every step of its solutions is a step of another skill, so it has only "result".
"""
from fractions import Fraction as _F


def _value(v):
    """The number a value is: a whole number, a fraction, a mixed number, or a product of these written "a × b"."""
    if isinstance(v, int) and not isinstance(v, bool):
        return _F(v)
    s = str(v).strip()
    if "×" in s:
        out = _F(1)
        for f in s.split("×"):
            out *= _value(f)
        return out
    if " " in s:
        w, f = s.split()
        return int(w) + _F(f)
    return _F(s)


def _count_of(x, u):
    unit = _value(u)
    if unit.numerator != 1:
        raise ValueError("not a unit fraction")
    n = _value(x) / unit
    if n.denominator != 1:
        raise ValueError("not a whole number of the unit")
    return f"{n.numerator}/{unit.denominator}"


RULES = {
    "count_unit_in": {
        "result": {
            "words": "how many of the unit fraction 1/d make the amount, written as that count over d",
            "run": _count_of,
            "same": lambda v: str(v).replace(" ", ""),
        },
    },
}
