"""Grade 4: frac_sub_like's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the problems' givens are: whole numbers
as numbers, fractions "7/12", mixed numbers "4 4/10"; a comparison is "<", "=" or ">".
"""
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


def _split_unit(v):
    """A fraction and the unit written after it ("80/100 m" -> ("80/100", "m")); "" where there is none."""
    if isinstance(v, str):
        head, _, tail = v.rpartition(" ")
        if head and tail.isalpha():
            return head, tail
    return v, ""


def _sub(x, y):
    (a, u), (b, w) = _split_unit(x), _split_unit(y)
    d = _den(a)
    if u != w or d != _den(b) or _val(a) < _val(b):
        raise ValueError("not fractions x >= y with one denominator and one unit")
    r = _frac(_val(a) - _val(b), d)
    return f"{r} {u}" if u else r


def _same(v):
    """The value, the denominator it is written with, and the unit: an improper fraction and the mixed number
    equal to it with the same denominator are the same result."""
    n, u = _split_unit(v)
    return [_value(n), _den(n), u]


RULES = {
    "frac_sub_like": {
        "result": {
            "words": "x minus y, for fractions with one denominator: the fraction with that denominator whose "
                     "numerator is x's numerator minus y's (the unit after both, where they have one, after it too); "
                     "the same number written as a mixed number with that denominator is the same result",
            "run": _sub,
            "same": _same,
        },
        "subtract": {
            "words": "take away y's count of the unit fraction from x's: the fraction with the shared denominator whose "
                     "numerator is x's numerator minus y's",
            "run": _sub,
            "same": _same,
        },
    },
}
