"""Grade 4: equiv_reduce's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", a mixed number "w n/d", as the problems
write them; a whole number (a common factor) is a number.
"""
import re as _re
from math import gcd as _gcd


def _frac(x):
    """(whole part, numerator, denominator) of "n/d" or "w n/d"."""
    m = _re.fullmatch(r"\s*(?:(\d+)\s+)?(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[3]) == 0:
        raise ValueError(f"not a fraction: {x!r}")
    return int(m[1]) if m[1] else None, int(m[2]), int(m[3])


def _write(w, n, d):
    return f"{n}/{d}" if w is None else f"{w} {n}/{d}"


def _whole(k):
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError(k)
    return k


def _divide(x, k):
    w, n, d = _frac(x)
    k = _whole(k)
    if n % k or d % k:
        raise ValueError(f"{k} doesn't divide both {n} and {d}")
    return _write(w, n // k, d // k)


def _largest(x):
    w, n, d = _frac(x)
    return _divide(x, _gcd(n, d))


def _result(result, x, k=None):
    """With k: x's numerator and denominator divided by k. Without: x in the largest units, or several equal
    fractions in larger units among which that one is."""
    if k is not None:
        return _frac(result) == _frac(_divide(x, k))
    best = _frac(_largest(x))
    if not isinstance(result, list):
        return _frac(result) == best
    w, n, d = _frac(x)
    got = [_frac(r) for r in result]
    ok = all(g[0] == w and g[2] < d and d % g[2] == 0 and n * g[2] == g[1] * d for g in got)
    return ok and best in got and len(set(got)) == len(got)


def _common_factor(result, x):
    w, n, d = _frac(x)
    return isinstance(result, int) and not isinstance(result, bool) and result > 1 and n % result == 0 \
        and d % result == 0


def _finish(x, k, part):
    """The reduced fraction, where one of its two numbers is already found (part) and the other is worked out."""
    w, n, d = _frac(x)
    if part * k not in (n, d):
        raise ValueError(f"{part} is neither the numerator nor the denominator divided by {k}")
    return _divide(x, k)


def _lowest(x):
    w, n, d = _frac(x)
    if _gcd(n, d) != 1:
        raise ValueError(f"{n} and {d} still have a common factor")
    return _write(w, n, d)


RULES = {
    "equiv_reduce": {
        "result": {
            "words": "with a number k that divides both: the fraction whose numerator and denominator are the "
                     "fraction's numerator and denominator, each divided by k (for a mixed number, its fraction "
                     "part's; the whole part stays). Without k: the fraction in the largest units, its numerator and "
                     "denominator divided by their greatest common factor (several equal fractions in larger units "
                     "are right where that one is among them)",
            "check": _result,
        },
        "common_factor": {
            "words": "a whole number greater than 1 that divides both the numerator and the denominator: the size of "
                     "the groups the units can be circled in, each group all selected or all not",
            "check": _common_factor,
        },
        "gcf": {
            "words": "the greatest whole number that divides both the numerator and the denominator",
            "run": lambda x: _gcd(*_frac(x)[1:]),
        },
        "finish": {
            "words": "with one of the two quotients already found, the other of the fraction's two numbers divided by "
                     "k, and the two quotients written as the new fraction (numerator over denominator)",
            "run": _finish,
            "same": _frac,
        },
        "lowest": {
            "words": "the fraction itself, found to be in the largest units: its numerator and denominator have no "
                     "common factor but 1 (a fraction where they still have one isn't taken)",
            "run": _lowest,
            "same": _frac,
        },
    },
}
