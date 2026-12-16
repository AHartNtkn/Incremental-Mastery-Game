"""Grade 4: groups_total_less_many's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are whole numbers, written as numbers; the amounts taken away
are a list.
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


def _num_same(v):
    return str(_val(v))


def _left(k, x, taken):
    return _out(_val(k) * _val(x) - sum(_val(t) for t in taken))


RULES = {
    "groups_total_less_many": {
        "result": {
            "words": "what is left of the total of k groups of size x once every amount taken away is taken from "
                     "it: k times x, less the sum of the amounts taken",
            "run": _left,
            "same": _num_same,
        },
    },
}
