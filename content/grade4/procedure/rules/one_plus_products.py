"""Grade 4: one_plus_products's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

A fraction is written "n/d"; a whole number times a unit fraction is written "k × 1/d", as as_whole_times_unit
writes it. A sum of such products is the list of them, in the order written.
"""
import re as _re


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)/(\d+)\s*", x) if isinstance(x, str) else None
    if not m or int(m[2]) == 0:
        raise ValueError(x)
    return int(m[1]), int(m[2])


def _product(p):
    m = _re.fullmatch(r"\s*(\d+) × 1/(\d+)\s*", p) if isinstance(p, str) else None
    if not m:
        raise ValueError(p)
    return int(m[1]), int(m[2])


def _result(x):
    n, d = _frac(x)
    if n <= d:
        raise ValueError(f"{x} is not greater than 1")
    return [f"{d} × 1/{d}", f"{n - d} × 1/{d}"]


def _join(whole, rest):
    (a, d), (b, e) = _product(whole), _product(rest)
    if a != d or d != e:
        raise ValueError("not one whole and more of the same unit fraction")
    return [whole, rest]


RULES = {
    "one_plus_products": {
        "result": {
            "words": "the fraction as one whole, its denominator times the unit fraction, plus its numerator less "
                     "its denominator times the unit fraction",
            "run": _result,
        },
        "join": {
            "words": "the one whole written as copies of the unit fraction and the rest written as copies of the "
                     "same unit fraction, put together as their sum, the whole first",
            "run": _join,
        },
    },
}
