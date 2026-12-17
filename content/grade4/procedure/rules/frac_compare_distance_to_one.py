"""Grade 4: frac_compare_distance_to_one's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", a mixed number "w n/d"; a comparison is
"<", "=" or ">", from the first number named to the second.
"""
import re
from fractions import Fraction as _F


def _split(v):
    """A whole number, fraction "n/d" or mixed number "w n/d" as (whole part as written, exact value)."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v, _F(v)
    s = str(v).strip()
    m = re.fullmatch(r"(\d+)(?:\s+(\d+)/(\d+))?", s) or re.fullmatch(r"()(\d+)/(\d+)", s)
    if not m:
        raise ValueError(v)
    w, n, d = m.groups()
    if n is None:
        return int(w), _F(int(w))
    if int(d) == 0:
        raise ValueError(v)
    w = int(w) if w else 0
    return w, w + _F(int(n), int(d))


def _q(v):
    return _split(v)[1]


def _cmp(a, b):
    return "<" if a < b else ">" if a > b else "="


def _flip(c):
    if c not in ("<", "=", ">"):
        raise ValueError(c)
    return {"<": ">", ">": "<", "=": "="}[c]


def _from_gaps(x_gap, y_gap, gaps):
    if _cmp(_q(x_gap), _q(y_gap)) != gaps:
        raise ValueError("the comparison isn't of the two gaps")
    return _flip(gaps)


def _same_whole(x, y, parts):
    if _split(x)[0] != _split(y)[0] or parts not in ("<", "=", ">"):
        raise ValueError("different whole parts")
    return parts


RULES = {
    "frac_compare_distance_to_one": {
        "result": {
            "words": "which of the two numbers is greater, or that they are equal: of two numbers just below the "
                     "same whole, the one farther from it is smaller",
            "run": lambda x, y: _cmp(_q(x), _q(y)),
        },
        "from_gaps": {
            "words": "two fractions below the same whole, given how far each falls short of it and how those gaps "
                     "compare: the one with the larger gap is the smaller, so the fractions compare as the gaps "
                     "reversed",
            "run": _from_gaps,
        },
        "vs": {
            "words": "a number compared with the benchmark b it is measured from (b written as a number or as a "
                     "fraction equal to it): \"<\" below it, \"=\" at it, \">\" above it",
            "run": lambda x, b: _cmp(_q(x), _q(b)),
        },
        "same_whole": {
            "words": "two mixed numbers with the same whole part compare as their fraction parts",
            "run": _same_whole,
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

RULES["frac_compare_distance_to_one"]["result"]["takes"] = lambda x, y: _tk_is_fraction(x) and _tk_is_fraction(y) and _tk_val(x) < 1 and _tk_val(y) < 1 and _tk_parts(x)[2] - _tk_parts(x)[1] == _tk_parts(y)[2] - _tk_parts(y)[1]
