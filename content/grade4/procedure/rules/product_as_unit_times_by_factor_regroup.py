"""Grade 4: product_as_unit_times_by_factor_regroup's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Fractions are written "n/d" and mixed numbers "w n/d"; a whole number
times a unit fraction is written "k × 1/d", as the problems write them. The given is the product as written,
"3 × 6/8". The result is the product as a whole number times the unit fraction of the fraction's denominator, and its
value (as a fraction or a mixed number: the same value in either form is right).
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
    if isinstance(v, int) and not isinstance(v, bool):
        return str(_F(v))
    w, n, d = _mixed(v)
    return str(w + _F(n, d))


def _times_unit(v):
    m = _re.fullmatch(r"\s*(\d+)\s*" + _X + r"\s*1\s*/\s*(\d+)\s*", str(v))
    if not m:
        raise ValueError(v)
    return f"{int(m[1])} {_X} 1/{int(m[2])}"


def _times(k, unit):
    w, n, d = _mixed(unit)
    if w or n != 1 or isinstance(k, bool) or not isinstance(k, int):
        raise ValueError((k, unit))
    return f"{k} {_X} 1/{d}"


RULES = {
    "product_as_unit_times_by_factor_regroup": {
        "result": {
            "words": "the product as a whole number times the unit fraction of the fraction's denominator (the whole "
                     "number times as many of those unit fractions as the fraction holds), and its value",
            "run": _result,
            "same": lambda v: [_times_unit(v[0]), _value(v[1])],
        },
        "times_unit": {
            "words": "the whole number times the count of unit fractions, written as that many of the unit fraction: "
                     "the count times the unit fraction",
            "run": _times,
            "same": _times_unit,
        },
    },
}
