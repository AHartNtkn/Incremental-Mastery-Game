"""Grade 4: equiv_scale's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", a mixed number "w n/d", as the problems
write them; a whole number is a number.
"""
import re as _re


def _frac(x):
    """(whole part, numerator, denominator) of "n/d" or "w n/d"."""
    m = _re.fullmatch(r"\s*(?:(\d+)\s+)?(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[3]) == 0:
        raise ValueError(f"not a fraction: {x!r}")
    return int(m[1]) if m[1] else None, int(m[2]), int(m[3])


def _write(w, n, d):
    return f"{n}/{d}" if w is None else f"{w} {n}/{d}"


def _scale(x, k):
    w, n, d = _frac(x)
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError(k)
    return _write(w, n * k, d * k)


def _times(part, k):
    if not all(isinstance(v, int) and not isinstance(v, bool) for v in (part, k)):
        raise ValueError((part, k))
    return part * k


def _finish(x, k, scaled):
    """The scaled fraction, where one of its two numbers is already found (scaled) and the other is worked out."""
    w, n, d = _frac(x)
    if scaled not in (n * k, d * k):
        raise ValueError(f"{scaled} is neither the numerator nor the denominator times {k}")
    return _scale(x, k)


def _same(v):
    return _frac(v)


RULES = {
    "equiv_scale": {
        "result": {
            "words": "the fraction whose numerator and denominator are the fraction's numerator and denominator, each "
                     "times the whole number (for a mixed number, its fraction part's; the whole part stays)",
            "run": _scale,
            "same": _same,
        },
        "times": {
            "words": "one of the fraction's two numbers (its numerator, the units selected, or its denominator, the "
                     "units in the whole) times the whole number: how many units there are once each unit is cut "
                     "into that many equal parts",
            "run": _times,
        },
        "finish": {
            "words": "with one of the two products already found, the other of the fraction's two numbers times the "
                     "whole number, and the two products written as the new fraction (numerator over denominator)",
            "run": _finish,
            "same": _same,
        },
    },
}
