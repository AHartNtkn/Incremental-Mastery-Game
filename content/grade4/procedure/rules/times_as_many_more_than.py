"""Grade 4: times_as_many_more_than's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the givens write them: whole numbers as
numbers, fractions "7/12", mixed numbers "14 7/12". A step that sets up a multiplication gives the list of the
numbers it multiplies.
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


RULES = {
    "times_as_many_more_than": {
        "result": {
            "words": "how much more k times the amount is than the amount: k − 1 times the amount, in any form "
                     "equal to it",
            "run": lambda a, k: _write((k - 1) * _val(a)),
            "same": _same_value,
        },
        "units_more": {
            "words": "the amount as 1 unit and k times it as k units: the k − 1 units that are more, and, where the "
                     "amount is taken in, the multiplication to do, [k − 1, the amount]",
            "run": lambda k, a=None: k - 1 if a is None else [k - 1, a],
        },
        "times_then_less": {
            "words": "k times the amount, less the amount: the multiplication to do first, [k, the amount]",
            "run": lambda a, k: [k, a],
        },
        "times_fraction": {
            "words": "a whole number times a fraction: the whole number times the count of the unit fraction, as "
                     "that many of the unit fraction (a fraction with the same denominator)",
            "run": lambda k, x: f"{k * int(x.split('/')[0])}/{x.split('/')[1]}",
        },
    },
}
