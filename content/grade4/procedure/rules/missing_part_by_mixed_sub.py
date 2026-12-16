"""Grade 4: missing_part_by_mixed_sub's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The whole and the parts are whole numbers, fractions "4/7" or mixed
numbers "1 1/4", as the problems' givens write them. Every step of the skill's solutions uses another skill whole, so
the skill has only its result.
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


RULES = {
    "missing_part_by_mixed_sub": {
        "result": {
            "words": "the other part: the whole minus the known part, in any form equal to it",
            "run": lambda whole, part: _out(_val(whole) - _val(part)),
            "same": _same,
        },
    },
}
