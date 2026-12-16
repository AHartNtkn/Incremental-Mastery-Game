"""Grade 4: mixed_rename's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: whole numbers as
numbers (a whole number a given writes as a string, such as "3", is the same number), fractions and mixed numbers
as strings ("5/4", "1 5/4").
"""
import re

_FORM = re.compile(r"^\s*(?:(\d+)\s+)?(\d+)/(\d+)\s*$|^\s*(\d+)\s*$")


def _form(v):
    """(whole, numerator, denominator) of a whole number, fraction or mixed number as written; a whole number has
    numerator 0 and denominator 1."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v, 0, 1
    m = _FORM.match(v) if isinstance(v, str) else None
    if not m:
        raise ValueError(v)
    if m[4] is not None:
        return int(m[4]), 0, 1
    return int(m[1] or 0), int(m[2]), int(m[3])


def _rename(x, d):
    w, n, den = _form(x)
    d = int(d)
    if d < 1 or w < 1 or (n and den != d):
        raise ValueError((x, d))
    w, n = w - 1, n + d
    return f"{n}/{d}" if w == 0 else f"{w} {n}/{d}"


def _same(v):
    """The number by its parts as written: the whole, the numerator and the denominator, not simplified."""
    w, n, d = _form(v)
    return [w, n, d] if n else [w, 0, 1]


RULES = {
    "mixed_rename": {
        "result": {
            "words": "the same number with one whole fewer and that whole written as d parts of 1/d added to its "
                     "fraction part: the whole part less 1, then the fraction whose numerator is the old numerator "
                     "(0 for a whole number) plus d, over d; no whole part written when it becomes 0",
            "run": _rename,
            "same": _same,
        },
    },
}
