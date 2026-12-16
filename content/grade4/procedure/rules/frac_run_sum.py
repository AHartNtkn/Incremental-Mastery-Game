"""Grade 4: frac_run_sum's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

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


def _n(n):
    if not (isinstance(n, int) and n > 0):
        raise ValueError("not a denominator")
    return n


def _pairs(n):
    n = _n(n)
    out = [[f"{k}/{n}", f"{n - k}/{n}"] for k in range((n + 1) // 2)]
    return out + ([f"{n // 2}/{n}"] if n % 2 == 0 else [])


def _middle(n):
    if _n(n) % 2:
        raise ValueError("an odd denominator: every fraction has a partner")
    return f"{n // 2}/{n}"


def _total(count, middle):
    return _mixed(_val(count) + _val(middle), _den(middle))


def _same_pairs(v):
    return sorted(sorted(p) if isinstance(p, list) else [p] for p in v)


RULES = {
    "frac_run_sum": {
        "result": {
            "words": "the sum of every fraction with denominator n from 0/n up to n/n: (n + 1)/2, in any form "
                     "equal to it",
            "run": lambda n: _plain(_F(_n(n) + 1, 2)),
            "same": _value,
        },
        "list": {
            "words": "every fraction with denominator n from 0/n up to n/n, in order",
            "run": lambda n: [f"{k}/{n}" for k in range(_n(n) + 1)],
        },
        "pair": {
            "words": "the fractions from 0/n up to n/n put in pairs that each add to 1, k/n with (n − k)/n; when n "
                     "is even, n/2 over n is its own partner and stands alone",
            "run": _pairs,
            "same": _same_pairs,
        },
        "middle": {
            "words": "the fraction that is its own partner: n/2 over n (n even)",
            "run": _middle,
        },
        "count_pairs": {
            "words": "how many pairs there are (a fraction standing alone is not a pair)",
            "run": lambda pairs: sum(1 for p in pairs if isinstance(p, list)),
        },
        "add_ones": {
            "words": "the sum of fractions each equal to 1: how many of them there are, as a whole number",
            "run": lambda xs: _plain(sum((_val(x) for x in xs), _F(0))),
        },
        "total": {
            "words": "the pairs' sum, 1 for each pair, together with the fraction standing alone, written as a "
                     "mixed number with that fraction's denominator",
            "run": _total,
            "same": _value,
        },
    },
}
