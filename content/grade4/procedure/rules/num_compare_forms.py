"""Grade 4: num_compare_forms's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number is a whole number, a decimal "6.07", a fraction "38/10", a
mixed number "6 7/10" or a record of place-value counts ({"0.1": 17}, {"1": 1, "0.1": 4}). A comparison is "<", "="
or ">", the first number against the second (x against y). Which of two numbers is greater may also be written as
the greater number itself (in any form equal to it), or "equal".
"""
import re
from fractions import Fraction as _F


def _num(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if isinstance(v, dict):
        return sum((_F(u) * c for u, c in v.items()), _F(0))
    s = str(v).strip().replace(",", "")
    m = re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", s)
    if m:
        return int(m[1]) + _F(int(m[2]), int(m[3]))
    if re.fullmatch(r"\d+/\d+|\d+(\.\d+)?|\.\d+", s):
        return _F(s)
    raise ValueError(v)


def _cmp(x, y):
    a, b = _num(x), _num(y)
    return {-1: "<", 0: "=", 1: ">"}[(a > b) - (a < b)]


def _decimal(q):
    if q.denominator == 1:
        return q.numerator
    s = format(float(q), "f").rstrip("0")
    if _F(s) != q:
        w, r = divmod(q, 1)
        return f"{int(w)} {r.numerator}/{r.denominator}" if w else f"{r.numerator}/{r.denominator}"
    return s


def _result(result, x, y):
    """Which is greater: the comparison x against y, or the greater number itself, or "equal"."""
    c = _cmp(x, y)
    if result in ("<", "=", ">"):
        return result == c
    if result == "equal":
        return c == "="
    try:
        return c != "=" and _num(result) == max(_num(x), _num(y))
    except (ValueError, TypeError, ZeroDivisionError):
        return False


def _chain(x_vs, y_vs):
    """x against y, from x and y each against one number between them."""
    if (x_vs, y_vs) in (("<", ">"), ("<", "="), ("=", ">")):
        return "<"
    if (x_vs, y_vs) in ((">", "<"), (">", "="), ("=", "<")):
        return ">"
    if x_vs == y_vs == "=":
        return "="
    raise ValueError("both on the same side of the number: it doesn't settle which is greater")


RULES = {
    "num_compare_forms": {
        "result": {
            "words": "which number is greater, or that they are equal, whatever way each is written: x against y, "
                     "\"<\", \"=\" or \">\" (or the greater number itself, or \"equal\")",
            "check": _result,
        },
        "rename": {
            "words": "the number written another way, as the same number: counts of units as the fraction or "
                     "decimal they make, a decimal as a mixed number over 10 or 100",
            "run": lambda x: _decimal(_num(x)),
            "same": lambda v: str(_num(v)),
        },
        "compare": {
            "words": "the first number against the second, once both are written so that they can be compared: "
                     "\"<\", \"=\" or \">\"",
            "run": _cmp,
        },
        "chain": {
            "words": "the first number against the second, from each one against a third number: a number below "
                     "it is less than a number above it",
            "run": _chain,
        },
    },
}
