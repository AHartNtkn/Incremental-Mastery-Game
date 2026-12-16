"""Grade 4: per_each_total's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the givens write them: whole numbers,
fractions ("3/4") and mixed numbers ("3 1/4"). A calculation set up for a later step is written as what it works
on: [[a, b, ...], d] for a/d + b/d + ... worked out as (a + b + ...)/d; [[n, a], d] for n times a/d worked out as
(n × a)/d; [[n, x], [n, y], ...] for n times each of x, y, ...
"""
import re as _re
from fractions import Fraction as _F


def _num(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if not isinstance(v, str):
        raise ValueError(v)
    s = v.strip().replace(",", "")
    m = _re.fullmatch(r"(\d+) (\d+)/(\d+)", s)
    if m:
        return int(m[1]) + _F(int(m[2]), int(m[3]))
    if _re.fullmatch(r"\d+/\d+|\d+", s):
        return _F(s)
    raise ValueError(v)


def _out(q):
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _frac(v):
    m = _re.fullmatch(r"(\d+)/(\d+)", v.strip()) if isinstance(v, str) else None
    if not m or int(m[2]) == 0:
        raise ValueError(v)
    return int(m[1]), int(m[2])


def _n(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError(n)
    return n


def _result(n, each=None, amounts=None):
    xs = each if each is not None else amounts
    if not isinstance(xs, list) or not xs:
        raise ValueError(xs)
    return _out(_n(n) * sum(_num(x) for x in xs))


def _same(v):
    return str(_num(v))


def _add_setup(each):
    fs = [_frac(x) for x in each]
    ds = {d for _, d in fs}
    if len(ds) != 1:
        raise ValueError("the fractions don't share a denominator")
    return [[a for a, _ in fs], ds.pop()]


def _times_setup(n, one):
    a, d = _frac(one)
    return [[_n(n), a], d]


def _over(numerator, denominator):
    if _n(denominator) == 0:
        raise ValueError(denominator)
    return f"{_n(numerator)}/{denominator}"


RULES = {
    "per_each_total": {
        "result": {
            "words": "the total for all n: n times the amount one needs (the amounts each one needs, added), in any "
                     "form equal to it",
            "run": _result,
            "same": _same,
        },
        "add_setup": {
            "words": "the amounts for one, fractions with one denominator, added by adding their numerators over that "
                     "denominator, set up as [[the numerators], the denominator]",
            "run": _add_setup,
        },
        "times_setup": {
            "words": "n times the amount for one, a fraction, set up as n times its numerator over its denominator: "
                     "[[n, the numerator], the denominator]",
            "run": _times_setup,
        },
        "distribute": {
            "words": "n times the amounts for one, set up as n times each amount, to be added afterwards: [[n, the "
                     "first amount], [n, the second amount], ...]",
            "run": lambda n, each: [[_n(n), x] for x in each],
        },
        "over": {
            "words": "a numerator worked out by a calculation set up over a denominator, written back over it: "
                     "the fraction numerator/denominator",
            "run": _over,
        },
    },
}
