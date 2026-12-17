"""Grade 4: frac_order's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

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


def _in_order(result, xs):
    return (isinstance(result, list) and sorted(map(str, result)) == sorted(map(str, xs))
            and all(_val(a) <= _val(b) for a, b in zip(result, result[1:])))


def _below_one(x):
    d, n = _den(x), _num(x)
    if not 0 <= n <= d:
        raise ValueError("not a fraction from 0 to 1")
    return f"{d}/{d} − {d - n}/{d}"


def _by_shortfall(shortfalls):
    return [_frac(1 - _val(s), _den(s)) for s in sorted(shortfalls, key=_val, reverse=True)]


RULES = {
    "frac_order": {
        "result": {
            "words": "every fraction of the list, each once, from least to greatest, written as the list writes "
                     "them; fractions equal in value may stand in either order",
            "check": _in_order,
        },
        "compare": {
            "words": "how the fraction x compares with the benchmark b: \"<\", \"=\" or \">\"",
            "run": lambda x, b: _cmp(x, b),
        },
        "below_one": {
            "words": "the fraction x written as 1 whole, in x's unit fraction, minus what x is short of 1",
            "run": _below_one,
        },
        "order": {
            "words": "the fractions from least to greatest, by where each lies on the number line; fractions equal "
                     "in value may stand in either order",
            "check": _in_order,
        },
        "by_shortfall": {
            "words": "the fractions that are short of 1 by these amounts, from least to greatest: the more a "
                     "fraction is short of 1, the less it is, so the shortfalls go from greatest to least, each "
                     "fraction being 1 minus its shortfall, in the shortfall's unit fraction",
            "run": _by_shortfall,
            "same": lambda v: [_value(x) for x in v],
        },
    },
}
