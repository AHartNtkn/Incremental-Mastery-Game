"""Grade 4: whole_times_frac's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The givens are k, a whole number, and x, a fraction "a/b" (and, where a
problem writes the fraction first, order: "x × k", which doesn't change the product). Fractions are strings "n/d",
mixed numbers "w n/d"; a fraction as a count of its unit fraction is written "a × 1/b", as as_whole_times_unit
writes it. A fraction whose numerator is a product still to be worked out is [[k, a], b], (k × a)/b: it is the same
fraction as "ka/b", with the same denominator.
"""
import re
from fractions import Fraction as _F


def _whole(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v
    if isinstance(v, str) and re.fullmatch(r"\s*\d+\s*", v):
        return int(v)
    raise ValueError(v)


def _parts(x):
    """A fraction as (numerator, denominator) as written: "a/b", "a × 1/b" or [[k, a], b]."""
    if isinstance(x, list) and len(x) == 2 and isinstance(x[0], list):
        (k, a), b = x
        return _whole(k) * _whole(a), _whole(b)
    if isinstance(x, str):
        m = re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", x) or re.fullmatch(r"\s*(\d+)\s*×\s*1\s*/\s*(\d+)\s*", x)
        if m and int(m[2]) > 0:
            return int(m[1]), int(m[2])
    raise ValueError(x)


def _value(v):
    """Any whole number, fraction or mixed number, as an exact number."""
    if isinstance(v, (int, str)) and not isinstance(v, bool):
        s = str(v).strip()
        m = re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", s)
        if m:
            return int(m[1]) + _F(int(m[2]), int(m[3]))
        if re.fullmatch(r"\d+", s):
            return _F(int(s))
    n, d = _parts(v)
    return _F(n, d)


def _written(q):
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _form(v):
    """A fraction by its numerator and denominator as written ((k × a)/b as ka/b); anything else as itself."""
    try:
        return list(_parts(v))
    except (ValueError, TypeError):
        return v


def _times(k, x, order=None):
    a, b = _parts(x)
    return f"{_whole(k) * a}/{b}"


def _repeat(k, x, order=None):
    _parts(x)
    return [x] * _whole(k)


def _add_copies(xs):
    ps = [_parts(x) for x in xs]
    if len({d for _, d in ps}) != 1:
        raise ValueError("not one denominator")
    return f"{sum(n for n, _ in ps)}/{ps[0][1]}"


def _unit_count(x):
    a, b = _parts(x)
    return f"{a} × 1/{b}"


def _over(n, d):
    return f"{_whole(n)}/{_whole(d)}"


def _known(x, m, mx):
    if _value(mx) != _whole(m) * _value(x):
        raise ValueError("mx isn't m copies of x")


def _split(k, x, m, mx):
    _known(x, m, mx)
    k, m = _whole(k), _whole(m)
    if not 0 < m < k:
        raise ValueError(m)
    return [mx, [k - m, x]]


def _scale(k, x, m, mx):
    _known(x, m, mx)
    return _written(_value(mx) * _whole(k) / _whole(m))


def _by_value(v):
    q = _value(v)
    return [q.numerator, q.denominator]


def _norm(e):
    return re.sub(r"\s*×\s*", " × ", re.sub(r"\s+", " ", str(e).strip()))


def _result(k, x, order=None, within=None):
    """k × x; where the product is the last factor of a longer product (within), that product with k × x replaced
    by it and the other factors kept as written."""
    p = _times(k, x)
    if within is None:
        return p
    w, tail = _norm(within), _norm(f"{k} × {x}")
    if not w.endswith(" × " + tail):
        raise ValueError("the product is not the last factor of the expression")
    return w[: -len(tail)] + p


def _result_same(v):
    """A value by its value; a product holding one, as its other factors and the value of its last."""
    if isinstance(v, str) and "×" in v:
        *head, last = _norm(v).split(" × ")
        return [head, _by_value(last)]
    return _by_value(v)


def _split_same(v):
    a, (j, x) = v
    return [_by_value(a), _whole(j), _by_value(x)]


RULES = {
    "whole_times_frac": {
        "result": {
            "words": "the product: the whole number times the fraction's numerator, over the fraction's denominator, "
                     "or any fraction, mixed number or whole number equal to it (the problems ask for its value); "
                     "where the product is the last factor of a longer product, that product with the product "
                     "found in its place",
            "run": _result,
            "same": _result_same,
        },
        "times": {
            "words": "the whole number times the fraction, as a fraction with the fraction's denominator: numerator "
                     "the whole number times the fraction's numerator (that product may be left to work out)",
            "run": _times,
            "same": _form,
        },
        "repeat": {
            "words": "the product written as a sum: the fraction added to itself as many times as the whole number "
                     "says",
            "run": _repeat,
        },
        "add_copies": {
            "words": "copies of one fraction added: the numerators added, over the fractions' denominator",
            "run": _add_copies,
            "same": _form,
        },
        "commute": {
            "words": "a fraction times a whole number written the other way round, the whole number first: the list "
                     "[whole number, fraction]",
            "run": lambda k, x, order=None: [_whole(k), x],
        },
        "unit_count": {
            "words": "the fraction as a count of its unit fraction: its numerator times one over its denominator",
            "run": _unit_count,
            "same": lambda v: re.sub(r"\s+", " ", str(v).strip()),
        },
        "over": {
            "words": "a count of the unit fraction one over d written as a fraction: the count over d",
            "run": _over,
            "same": _form,
        },
        "split": {
            "words": "the whole number split into a part m whose product with the fraction is already known (mx) and "
                     "the rest: the product written as mx plus the rest times the fraction, the list [mx, [rest, "
                     "fraction]]",
            "run": _split,
            "same": _split_same,
        },
        "scale": {
            "words": "the product found from the known product of m copies of the fraction (mx): mx times the whole "
                     "number, divided by m; any form equal to it",
            "run": _scale,
            "same": _by_value,
        },
    },
}
