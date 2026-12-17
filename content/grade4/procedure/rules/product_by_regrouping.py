"""Grade 4: product_by_regrouping's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's solutions uses another skill (factor_regroup,
times_ten, unit_times_digit and the base), so the skill has only its result.
"""


def _is_whole(x):
    return isinstance(x, int) and not isinstance(x, bool) and x >= 0


def _product(a, b):
    if not (_is_whole(a) and _is_whole(b)):
        raise ValueError((a, b))
    return a * b


RULES = {
    "product_by_regrouping": {
        "result": {
            "words": "a times b, found by writing the multiple of ten as a factor times a power of ten and regrouping "
                     "the factors",
            "run": _product,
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

RULES["product_by_regrouping"]["result"]["takes"] = lambda a, b: a % 10 == 0 or b % 10 == 0
