"""Grade 4: frac_compare_same_part's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d" as given (not reduced); a comparison is
"<", "=" or ">", read from the first number named to the second.
"""
import re
from fractions import Fraction as _F


def _parts(x):
    """A fraction "n/d" (or a whole number, over 1) as (n, d), as written."""
    if isinstance(x, bool):
        raise ValueError(x)
    if isinstance(x, int):
        return x, 1
    m = re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m.group(2)) == 0:
        raise ValueError(x)
    return int(m.group(1)), int(m.group(2))


def _cmp(a, b):
    return "<" if a < b else ">" if a > b else "="


def _flip(c):
    if c not in ("<", "=", ">"):
        raise ValueError(c)
    return {"<": ">", ">": "<", "=": "="}[c]


def _result(x, y):
    (a, d), (b, e) = _parts(x), _parts(y)
    if a != b and d != e:
        raise ValueError("neither the same unit nor the same count")
    return _cmp(_F(a, d), _F(b, e))


def _same_unit(x, y):
    (a, d), (b, e) = _parts(x), _parts(y)
    if d != e:
        raise ValueError("different units")
    return _cmp(a, b)


def _same_count(x, y, units):
    (a, d), (b, e) = _parts(x), _parts(y)
    if a != b or units not in ("<", "=", ">"):
        raise ValueError("different counts")
    return units


RULES = {
    "frac_compare_same_part": {
        "result": {
            "words": "which of the two fractions is greater, or that they are equal: with the same unit, the one "
                     "with more of it; with the same count, the one whose unit is larger",
            "run": _result,
        },
        "same_unit": {
            "words": "two fractions with the same denominator compare as their numerators: more of the same unit "
                     "is more",
            "run": _same_unit,
        },
        "part_counts": {
            "words": "how many parts make the whole for each fraction, compared: the two denominators compared",
            "run": lambda x, y: _cmp(_parts(x)[1], _parts(y)[1]),
        },
        "units_from_counts": {
            "words": "the same whole cut into more parts has smaller parts: the comparison of the unit fractions "
                     "is the comparison of the part counts reversed",
            "run": lambda counts: _flip(counts),
        },
        "unit_sizes": {
            "words": "the two fractions' unit fractions compared: the one with the smaller denominator is larger",
            "run": lambda x, y: _flip(_cmp(_parts(x)[1], _parts(y)[1])),
        },
        "same_count": {
            "words": "two fractions with the same numerator compare as their unit fractions: the same number of "
                     "larger units is more",
            "run": _same_count,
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

RULES["frac_compare_same_part"]["result"]["takes"] = lambda x, y: _tk_is_fraction(x) and _tk_is_fraction(y) and (_tk_parts(x)[2] == _tk_parts(y)[2] or _tk_parts(x)[1] == _tk_parts(y)[1])
