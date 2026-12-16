"""Grade 4: times_missing_frac's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the givens write them: whole numbers as
numbers, fractions "4/8". A step that splits the product's unit fractions into k equal groups gives what the next
multiplication works on: [how many unit fractions in each group, the unit fraction].
"""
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


def _split(k, p):
    n, d = (int(x) for x in p.split("/"))
    if n % k:
        raise ValueError("the numerator isn't a multiple of k")
    return [n // k, f"1/{d}"]


def _confirm(k, x, p):
    if k * _val(x) != _val(p):
        raise ValueError("k times the fraction isn't the product")
    return x


RULES = {
    "times_missing_frac": {
        "result": {
            "words": "the unknown fraction that, times k, makes the product: the product divided by k, in any form "
                     "equal to it",
            "run": lambda k, p: _write(_val(p) / k),
            "same": _same_value,
        },
        "split": {
            "words": "the product as a count of its unit fraction, that count shared into k equal groups: how many "
                     "unit fractions in each group, and the unit fraction",
            "run": _split,
        },
        "confirm": {
            "words": "a fraction that, times k, makes the product: that fraction, the unknown",
            "run": _confirm,
        },
    },
}
