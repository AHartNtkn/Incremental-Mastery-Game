"""Grade 4: total_less_by's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers; fractions and mixed numbers are strings as
written ("5 6/8"). Every step of the skill's solutions uses another skill whole (adding and taking away mixed
numbers), so the skill has only its result. The result is right by its value: the skill asks for no particular form.
"""
import math
import re
from fractions import Fraction as _F


def _term(v):
    """(exact value, denominator as written or None) of a whole number, fraction or mixed number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v), None
    s = str(v).strip().replace(",", "")
    m = re.fullmatch(r"(?:(\d+)\s+)?(\d+)/(\d+)", s)
    if m:
        return int(m[1] or 0) + _F(int(m[2]), int(m[3])), int(m[3])
    if re.fullmatch(r"\d+", s):
        return _F(int(s)), None
    raise ValueError(v)


def _write(q, den):
    w, r = divmod(q.numerator * (den // q.denominator), den)
    if r == 0:
        return w
    return f"{r}/{den}" if w == 0 else f"{w} {r}/{den}"


def _total_less_by(xs, d):
    terms = [_term(x) for x in xs] + [_term(d)]
    if len(xs) < 2:
        raise ValueError("fewer than two amounts")
    q = sum((t for t, _ in terms[:-1]), _F(0)) - terms[-1][0]
    if q < 0:
        raise ValueError("more taken away than the total")
    den = 1
    for _, dn in terms:
        if dn:
            den = den * dn // math.gcd(den, dn)
    return _write(q, den)


RULES = {
    "total_less_by": {
        "result": {
            "words": "the amounts added, less d: the total minus d, written over the denominator they share",
            "run": _total_less_by,
            "same": lambda v: str(_term(v)[0]),
        },
    },
}
