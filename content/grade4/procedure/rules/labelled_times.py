"""Grade 4: labelled_times's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A table is a record from each label to its amount, as the problems'
givens write it ("6 1/2"); an amount is a whole number, a fraction "5/8" or a mixed number "1 5/8"; a label is a
string. Two numbers a step leaves to be multiplied are a list of the two; a fraction whose numerator is still to be
multiplied out is [[the numerator's two factors], denominator].
"""
from fractions import Fraction as _F


def _val(v):
    """An exact number from a value as the problems write it: 12, "1,000", "4.50", "3/4" or "1 1/3"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, (int, _F)):
        return _F(v)
    if isinstance(v, float):
        return _F(str(v))
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if " " in s:
            w, f = s.split(" ")
            return int(w) + _F(f)
        return _F(s)
    raise ValueError(v)


def _out(q):
    """An exact number as the problems write it: a whole number, else a fraction "n/d"."""
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _parts(a):
    """A mixed number's whole number and fraction, the two amounts that make it."""
    q = _val(a)
    w = q.numerator // q.denominator
    if w == 0 or w == q:
        raise ValueError(f"{a} is not a mixed number")
    return [w, _out(q - w)]


def _distribute(k, a):
    parts = a if isinstance(a, list) else _parts(a)
    return [[k, p] for p in parts]


def _numerator(factors, d):
    a, b = factors
    n = _val(a) * _val(b)
    if n.denominator != 1 or not isinstance(d, int):
        raise ValueError("not whole numbers")
    return f"{n.numerator}/{d}"


def _is_label(result, table, target):
    return isinstance(result, str) and result in table and _val(table[result]) == _val(target)


RULES = {
    "labelled_times": {
        "result": {
            "words": "the label in the table whose amount is k times a (in any form equal to it)",
            "check": lambda result, table, a, k: _is_label(result, table, _val(k) * _val(a)),
        },
        "split": {
            "words": "k times a mixed number a: k, and a written as its whole number plus its fraction, the parts k "
                     "multiplies",
            "run": lambda k, a: [k, _parts(a)],
        },
        "distribute": {
            "words": "k times an amount a that is a whole number plus a fraction (given as the mixed number or as "
                     "those two parts): k times each part, the products to find, in the order of the parts",
            "run": _distribute,
        },
        "numerator": {
            "words": "a fraction whose numerator is a product still to be found: the fraction with that product as "
                     "its numerator and the same denominator",
            "run": _numerator,
        },
        "find": {
            "words": "a label in the table whose amount equals the target amount (in any form equal to it)",
            "check": _is_label,
        },
    },
}
