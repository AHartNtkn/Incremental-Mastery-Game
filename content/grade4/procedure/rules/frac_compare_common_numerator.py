"""Grade 4: frac_compare_common_numerator's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the problems' givens are: a whole number as
a number (or "1"), a fraction "7/12", a mixed number "4 4/10". A comparison is "<", "=" or ">", read as the first
number named (x, or what x was renamed to) against the second.

Its own steps choose a common numerator, compare how many parts make a whole, and carry a comparison back to
x and y (from their fractional parts, or from how far each falls short of the next whole number).
"""
from fractions import Fraction as _F
import math


def _q(v):
    """The exact value of a whole number, a fraction "n/d" or a mixed number "w n/d"."""
    if isinstance(v, bool) or not isinstance(v, (int, str)):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    p = v.split()
    if len(p) == 2 and "/" not in p[0] and "/" in p[1]:
        return int(p[0]) + _F(p[1])
    if len(p) != 1:
        raise ValueError(v)
    return _F(p[0])


def _cmp(a, b):
    return "<" if a < b else ">" if a > b else "="


def _comparison(c):
    if c not in ("<", "=", ">"):
        raise ValueError(c)
    return c


def _whole(v):
    """The whole number of ones in a number (for a fraction more than 1, the ones it makes)."""
    return math.floor(_q(v))


def _same_whole(x, y, parts):
    if _whole(x) != _whole(y):
        raise ValueError("different whole parts")
    return _comparison(parts)


def _nd(v):
    """A fraction "n/d" as written, as (n, d)."""
    if not isinstance(v, str) or v.count("/") != 1 or " " in v.strip():
        raise ValueError(v)
    n, d = (int(t) for t in v.split("/"))
    if d == 0:
        raise ValueError(v)
    return n, d


def _common_multiple(result, a, b):
    return isinstance(result, int) and not isinstance(result, bool) and result > 0 and result % a == 0 \
        and result % b == 0


def _flip(c):
    return {"<": ">", ">": "<", "=": "="}[_comparison(c)]


def _from_gaps(x_gap, y_gap, gaps):
    if _cmp(_q(x_gap), _q(y_gap)) != gaps:
        raise ValueError("the comparison isn't of the two gaps")
    return _flip(gaps)


RULES = {
    "frac_compare_common_numerator": {
        "result": {
            "words": "how x compares with y: \"<\" when x is less, \">\" when x is greater, \"=\" when they are the "
                     "same number",
            "run": lambda x, y: _cmp(_q(x), _q(y)),
        },
        "common_numerator": {
            "words": "a common numerator for two fractions: any whole number that both numerators divide",
            "check": _common_multiple,
        },
        "part_counts": {
            "words": "how many equal parts make one whole for each of two fractions, compared: the two denominators "
                     "compared",
            "run": lambda x, y: _cmp(_nd(x)[1], _nd(y)[1]),
        },
        "same_whole": {
            "words": "two numbers with the same whole number of ones compare as the parts of them beyond those ones "
                     "(their fractional parts, renamed or not) compare",
            "run": _same_whole,
        },
        "from_gaps": {
            "words": "two numbers just below the same whole number, given how far each falls short of it and how "
                     "those gaps compare: the one with the larger gap is the smaller, so the numbers compare as the "
                     "gaps reversed",
            "run": _from_gaps,
        },
    },
}


# ---- what the skill takes (its definition's takes), for picking among the methods of its question (procedure/rules.py)
from fractions import Fraction as _TF


def _tk_parts(v):
    """(whole, numerator, denominator) of a whole number, "a/b" or "w a/b"; numerator and denominator None for a
    whole number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v, None, None
    p = str(v).strip().split()
    w = int(p[0]) if len(p) == 2 else 0
    f = p[-1]
    if "/" not in f:
        return int(f), None, None
    n, d = f.split("/")
    return w, int(n), int(d)


def _tk_val(v):
    w, n, d = _tk_parts(v)
    return _TF(w) + (_TF(n, d) if d else 0)


def _tk_is_fraction(v):
    w, n, d = _tk_parts(v)
    return d is not None and len(str(v).split()) == 1


def _tk_single_digit_times_power_of_ten(n):
    t = str(n)
    return t[0] != "0" and set(t[1:]) <= {"0"}

RULES["frac_compare_common_numerator"]["result"]["takes"] = lambda x, y: _tk_is_fraction(x) and _tk_is_fraction(y) and _tk_parts(x)[2] != _tk_parts(y)[2] and _tk_parts(x)[1] != _tk_parts(y)[1]
