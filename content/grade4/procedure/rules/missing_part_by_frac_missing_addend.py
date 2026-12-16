"""Grade 4: missing_part_by_frac_missing_addend's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The whole is a whole number; the part and the other part are fractions
"3/7", mixed numbers "2 5/10" or decimals "0.8", as the problems' givens write them. Several forms of the other part
listed together ("8/10" and "0.8") are each that part.
"""
from fractions import Fraction as _F

def _val(v):
    """An exact number from a value: 12, "1,000", "3/4", "1 1/3" or "0.4"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if " " in s:
            w, f = s.split(" ")
            return int(w) + _F(f)
        return _F(s)
    raise ValueError(v)


def _out(q):
    """An exact number as the problems write it: a whole number, else \"n/d\", else \"w n/d\"."""
    q = _F(q)
    if q.denominator == 1:
        return int(q)
    w, r = divmod(q.numerator, q.denominator)
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _same(v):
    """Numbers equal in value are equal; several forms of one number, listed together, are that number."""
    if isinstance(v, list):
        vals = {str(_val(x)) for x in v}
        if len(vals) != 1:
            raise ValueError("forms of different numbers")
        return vals.pop()
    return str(_val(v))


def _rest(whole, part):
    """The whole ones of the whole that come after the one the part ends in."""
    w, p = _val(whole), _val(part)
    if w.denominator != 1 or p.denominator == 1 or not 0 < p < w:
        raise ValueError("not a whole number and a part of it that ends inside one of its ones")
    return _out(w - (p.numerator // p.denominator + 1))


RULES = {
    "missing_part_by_frac_missing_addend": {
        "result": {
            "words": "the other part: the whole minus the known part, in any form equal to it",
            "run": lambda whole, part: _out(_val(whole) - _val(part)),
            "same": _same,
        },
        "whole_rest": {
            "words": "a whole number and a part of it whose last one is only partly filled: how many whole ones of "
                     "the whole come after that one, the whole minus the part's whole number minus 1",
            "run": _rest,
        },
    },
}
