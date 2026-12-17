"""Grade 4: frac_missing_addend's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. frac_missing_addend is the question its methods answer (labels.json
method_of): a step that uses it names the question, so only its result is ruled here; the methods' own steps are in
rules/frac_missing_addend_count_up.py and rules/frac_missing_addend_parts.py, which reuse these helpers. Numbers are written the way the problems' givens are: whole numbers
as numbers, fractions "7/12", mixed numbers "4 4/10"; a comparison is "<", "=" or ">".
"""
import math as _math
from fractions import Fraction as _F


def _val(v):
    """The exact value of a number written the way the givens write it: a whole number, "7/12", "4 4/10",
    "4.50", or a sum or product of those written with " + ", " − " or " × "."""
    if isinstance(v, bool):
        raise ValueError("not a number")
    if isinstance(v, int):
        return _F(v)
    if not isinstance(v, str):
        raise ValueError("not a number")
    s = v.strip()
    for op in (" + ", " − ", " × "):
        if op in s:
            left, right = s.rsplit(op, 1)
            a, b = _val(left), _val(right)
            return a + b if op == " + " else a - b if op == " − " else a * b
    parts = s.split()
    if len(parts) == 2:
        return _F(int(parts[0])) + _val(parts[1])
    if len(parts) != 1:
        raise ValueError("not a number")
    if "/" in s:
        n, d = s.split("/")
        return _F(int(n), int(d))
    return _F(s)


def _den(v):
    """The denominator a fraction or mixed number is written with (1 for a whole number)."""
    if isinstance(v, str) and "/" in v and not any(op in v for op in (" + ", " − ", " × ")):
        return int(v.split()[-1].split("/")[1])
    return 1


def _num(v):
    """The numerator a fraction is written with."""
    if not (isinstance(v, str) and "/" in v and len(v.split()) == 1):
        raise ValueError("not a fraction")
    return int(v.split("/")[0])


def _frac(q, d):
    """The number q written as a fraction with denominator d."""
    n = q * d
    if n.denominator != 1:
        raise ValueError("not a whole number of that unit")
    return f"{n.numerator}/{d}"


def _mixed(q, d):
    """The number q written with denominator d: a fraction below 1, a whole number, or a mixed number."""
    w, r = divmod(q * d, d)
    if r.denominator != 1:
        raise ValueError("not a whole number of that unit")
    if w == 0:
        return f"{r.numerator}/{d}"
    return int(w) if r == 0 else f"{int(w)} {r.numerator}/{d}"


def _plain(q):
    """An exact number as a whole number where it is one, otherwise as a fraction in lowest terms."""
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _value(v):
    """A form in which numbers equal in value are equal."""
    return str(_val(v))


def _cmp(a, b):
    """"<", "=" or ">": how a compares with b."""
    x, y = _val(a), _val(b)
    return "<" if x < y else "=" if x == y else ">"


def _whole(v):
    return _math.floor(_val(v))


def _missing(a, s):
    return _plain(_val(s) - _val(a))


def _missing_count(a, s):
    d = _den(a)
    if _val(s) < _val(a):
        raise ValueError("the sum is less than the addend")
    return _mixed(_val(s) - _val(a), d)


def _parts_target(a, s):
    d = _den(a)
    fa, fs = _val(a) - _whole(a), _val(s) - _whole(s)
    return _frac(fs + (1 if fs < fa else 0), d)


def _whole_part(s, a, carry):
    r = _whole(s) - _whole(a) - _val(carry)
    if r < 0:
        raise ValueError("the sum's whole part is too small")
    return _plain(r)


def _join(w, f):
    if not 0 <= _val(f) < 1 or _val(w) != _whole(w):
        raise ValueError("not a whole number and a fraction less than 1")
    return _mixed(_val(w) + _val(f), _den(f))


RESULT = {
    "words": "the unknown addend: the sum s minus the known addend a, in any form equal to it",
    "run": _missing,
    "same": _value,
}

RULES = {
    "frac_missing_addend": {
        "result": RESULT,
    },
}
