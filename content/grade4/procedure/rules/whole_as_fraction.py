"""Grade 4: whole_as_fraction's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3. The skill's givens are w, a whole number, and d, a denominator; or w, a fraction whose numerator
is a multiple of its denominator (d then needn't be given). Whole numbers are numbers (a whole number a given writes
as a string, such as "1", is the same number), fractions strings "n/d". The skill has no solutions of its own, so
its one rule is its result.
"""
import re


def _whole(w):
    if isinstance(w, bool):
        raise ValueError(w)
    if isinstance(w, int):
        return w
    if isinstance(w, str) and re.fullmatch(r"\s*\d+\s*", w):
        return int(w)
    raise ValueError(w)


def _run(w, d=None):
    if isinstance(w, str) and "/" in w:
        m = re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", w)
        if not m or int(m[2]) == 0 or int(m[1]) % int(m[2]):
            raise ValueError(w)
        if d is not None and int(d) != int(m[2]):
            raise ValueError("d isn't the fraction's denominator")
        return int(m[1]) // int(m[2])
    d = _whole(d)
    if d < 1:
        raise ValueError(d)
    return f"{_whole(w) * d}/{d}"


def _same(v):
    """A whole number by its value; a fraction by its numerator and denominator as written."""
    if isinstance(v, str) and "/" in v:
        n, d = v.split("/")
        return [int(n), int(d)]
    return _whole(v)


RULES = {
    "whole_as_fraction": {
        "result": {
            "words": "the whole number written as a fraction with denominator d: numerator the whole number times d, "
                     "over d; or, the other way, a fraction whose numerator is a multiple of its denominator written "
                     "as the whole number it is: its numerator divided by its denominator",
            "run": _run,
            "same": _same,
        },
    },
}
