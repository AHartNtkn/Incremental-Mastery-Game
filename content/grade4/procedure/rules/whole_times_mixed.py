"""Grade 4: whole_times_mixed's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The given is expr, the product as the problems write it, a whole number
and a mixed number in either order ("3 × 7 3/4", "4 5/6 × 9"). Whole numbers are numbers, fractions strings "n/d",
mixed numbers "w n/d"; a mixed number's two parts are [whole, fraction], as mixed_notation writes them. A sum of two
products still to be worked out is the list of the products, each the list of its two factors:
[[3, 7], [3, "3/4"]] is (3 × 7) + (3 × 3/4).
"""
import re
from fractions import Fraction as _F

_NUM = r"\d+(?:\s+\d+/\d+|/\d+)?"


def _whole(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v
    if isinstance(v, str) and re.fullmatch(r"\s*\d+\s*", v):
        return int(v)
    raise ValueError(v)


def _value(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    s = str(v).strip()
    m = re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", s) or re.fullmatch(r"()(\d+)/(\d+)", s)
    if m:
        return int(m[1] or 0) + _F(int(m[2]), int(m[3]))
    return _F(_whole(s))


def _mixed(v):
    """A mixed number, as a string or as [whole, fraction], as (whole, "n/d")."""
    if isinstance(v, list) and len(v) == 2:
        w, f = v
    else:
        m = re.fullmatch(r"\s*(\d+)\s+(\d+/\d+)\s*", str(v))
        if not m:
            raise ValueError(v)
        w, f = m[1], m[2]
    if not re.fullmatch(r"\d+/\d+", str(f)):
        raise ValueError(v)
    return _whole(w), f


def _factors(expr):
    """(the whole number, the mixed number) of a product written "k × w n/d" or "w n/d × k"."""
    m = re.fullmatch(rf"\s*({_NUM})\s*×\s*({_NUM})\s*", str(expr))
    if not m:
        raise ValueError(expr)
    a, b = m[1], m[2]
    if re.fullmatch(r"\d+", a):
        return int(a), b
    if re.fullmatch(r"\d+", b):
        return int(b), a
    raise ValueError(expr)


def _written(q):
    w, r = divmod(q.numerator, q.denominator)
    if r == 0:
        return w
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _product(expr):
    k, m = _factors(expr)
    return _written(k * _value(m))


def _distribute(expr=None, k=None, m=None):
    if expr is not None:
        k, m = _factors(expr)
    w, f = _mixed(m)
    k = _whole(k)
    return [[k, w], [k, f]]


def _canon_sum(v):
    """Products by their factors, in any order, and the sum's terms in any order."""
    return sorted(sorted(str(x) for x in p) for p in v)


def _times(k, x):
    m = re.fullmatch(r"\s*(\d+)/(\d+)\s*", str(x))
    if not m:
        raise ValueError(x)
    return f"{_whole(k) * int(m[1])}/{m[2]}"


def _to_whole(x):
    q = _value(x)
    if q.denominator != 1 or "/" not in str(x):
        raise ValueError(x)
    return q.numerator


def _add(xs):
    return _written(sum((_value(x) for x in xs), _F(0)))


def _by_value(v):
    q = _value(v)
    return [q.numerator, q.denominator]


RULES = {
    "whole_times_mixed": {
        "result": {
            "words": "the product of the whole number and the mixed number, in any form equal to it",
            "run": _product,
            "same": _by_value,
        },
        "distribute": {
            "words": "the whole number times the mixed number written as the whole number times the mixed number's "
                     "whole part, plus the whole number times its fraction part",
            "run": _distribute,
            "same": _canon_sum,
        },
        "frac_times": {
            "words": "the whole number times the fraction, as a fraction with the fraction's denominator: numerator "
                     "the whole number times the fraction's numerator",
            "run": _times,
        },
        "to_whole": {
            "words": "a fraction whose numerator is a multiple of its denominator, as the whole number it is: the "
                     "numerator divided by the denominator",
            "run": _to_whole,
        },
        "add": {
            "words": "a whole number and a mixed number added: the whole numbers added, the fraction kept; any form "
                     "equal to the sum",
            "run": _add,
            "same": _by_value,
        },
    },
}
