"""Grade 4: whole_times_frac_mixed's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The givens are k, a whole number, and x, a fraction "a/b". Whole numbers
are numbers, fractions strings "n/d", mixed numbers "w n/d". A fraction whose numerator is a product still to be
worked out is [[k, a], b], (k × a)/b: the same fraction as "ka/b", with the same denominator.
"""
import re


def _whole(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v
    if isinstance(v, str) and re.fullmatch(r"\s*\d+\s*", v):
        return int(v)
    raise ValueError(v)


def _parts(x):
    if isinstance(x, list) and len(x) == 2 and isinstance(x[0], list):
        (k, a), b = x
        return _whole(k) * _whole(a), _whole(b)
    if isinstance(x, str):
        m = re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", x)
        if m and int(m[2]) > 0:
            return int(m[1]), int(m[2])
    raise ValueError(x)


def _form(v):
    """A whole number by its value; a fraction or mixed number by its numbers as written ((k × a)/b as ka/b)."""
    if isinstance(v, str):
        m = re.fullmatch(r"\s*(\d+)\s+(\d+)/(\d+)\s*", v)
        if m:
            return ["mixed", int(m[1]), int(m[2]), int(m[3])]
    try:
        return ["whole", _whole(v)]
    except ValueError:
        pass
    try:
        return ["fraction", *_parts(v)]
    except (ValueError, TypeError):
        return v


def _product(k, x):
    """k × a/b as a whole number, or as a mixed number with denominator b whose fraction is less than 1."""
    a, b = _parts(x)
    n = _whole(k) * a
    w, r = divmod(n, b)
    return w if r == 0 else f"{w} {r}/{b}"


def _times(k, x):
    a, b = _parts(x)
    return f"{_whole(k) * a}/{b}"


def _repeat(k, x):
    _parts(x)
    return [x] * _whole(k)


def _to_whole(x):
    n, d = _parts(x)
    if n % d:
        raise ValueError("not a whole number")
    return n // d


RULES = {
    "whole_times_frac_mixed": {
        "result": {
            "words": "the product as a whole number, or as a mixed number with the fraction's denominator whose "
                     "fraction is less than 1",
            "run": _product,
            "same": _form,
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
        "to_whole": {
            "words": "a fraction whose numerator is a multiple of its denominator, as the whole number it is: the "
                     "numerator divided by the denominator",
            "run": _to_whole,
        },
    },
}
