"""Grade 4: product_as_unit_times's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Fractions are written "n/d" and mixed numbers "w n/d"; a whole number
times a unit fraction is written "k × 1/d"; a product whose numerator is still to be multiplied is written
"(k × n)/d", as the problems write them. The given is the product as written, "4 × 6 2/3". The result is the product as
a whole number times the unit fraction of the fraction's denominator, and its value (as a fraction or a mixed number:
the same value in either form is right).
"""
import re as _re
from fractions import Fraction as _F

_X = "×"


def _mixed(x):
    """A mixed number "w n/d" or a fraction "n/d" as (w, n, d)."""
    m = _re.fullmatch(r"\s*(?:(\d+)\s+)?(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[3]) == 0:
        raise ValueError(x)
    return int(m[1] or 0), int(m[2]), int(m[3])


def _factors(expr):
    """"k × frac" (either order) as (k, w, n, d)."""
    parts = [p.strip() for p in str(expr).split(_X)]
    if len(parts) != 2:
        raise ValueError(expr)
    for k, f in (parts, parts[::-1]):
        if _re.fullmatch(r"\d+", k) and "/" in f:
            return (int(k),) + _mixed(f)
    raise ValueError(expr)


def _result(expr):
    k, w, n, d = _factors(expr)
    count = k * (w * d + n)
    return [f"{count} {_X} 1/{d}", f"{count}/{d}"]


def _value(v):
    """A fraction, mixed number or whole number's exact value, as text."""
    if isinstance(v, int) and not isinstance(v, bool):
        return str(_F(v))
    w, n, d = _mixed(v)
    return str(w + _F(n, d))


def _times_unit(v):
    m = _re.fullmatch(r"\s*(\d+)\s*" + _X + r"\s*1\s*/\s*(\d+)\s*", str(v))
    if not m:
        raise ValueError(v)
    return f"{int(m[1])} {_X} 1/{int(m[2])}"


def _same_result(v):
    return [_times_unit(v[0]), _value(v[1])]


def _multiply(k, x):
    w, n, d = _mixed(x)
    if w:
        raise ValueError("the fraction must be a single fraction, not a mixed number")
    return f"({k} {_X} {n})/{d}"


def _times(k, unit):
    w, n, d = _mixed(unit)
    if w or n != 1 or isinstance(k, bool) or not isinstance(k, int):
        raise ValueError((k, unit))
    return f"{k} {_X} 1/{d}"


def _over(n, d):
    if any(isinstance(v, bool) or not isinstance(v, int) for v in (n, d)) or d < 1:
        raise ValueError((n, d))
    return f"{n}/{d}"


RULES = {
    "product_as_unit_times": {
        "result": {
            "words": "the product as a whole number times the unit fraction of the fraction's denominator (the whole "
                     "number times as many of those unit fractions as the fraction holds), and its value",
            "run": _result,
            "same": _same_result,
        },
        "multiply": {
            "words": "a whole number times a fraction, written as one fraction over the same denominator whose "
                     "numerator is the whole number times the fraction's numerator, not yet multiplied out",
            "run": _multiply,
            "same": lambda v: _re.sub(r"\s+", "", str(v)),
        },
        "times_unit": {
            "words": "the whole number times the fraction's numerator, worked out, written as that many of the unit "
                     "fraction of its denominator: the count times the unit fraction",
            "run": _times,
            "same": _times_unit,
        },
        "over": {
            "words": "the numerator worked out, written over the denominator: one fraction",
            "run": _over,
            "same": lambda v: _re.sub(r"\s+", "", str(v)),
        },
    },
}
