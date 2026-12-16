"""Grade 4: mixed_notation's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: whole numbers as
numbers (a whole number a given writes as a string, such as "3", is the same number), fractions and mixed numbers
as strings ("3/4", "4 3/4").

The skill goes both ways: a whole number and a fraction less than 1, added, written as one mixed number; and a
mixed number written as its whole part and its fraction part, the list [whole, fraction].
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


def _is_whole(v):
    w, n, d = _form(v)
    return n == 0 and d == 1


def _join(a, b):
    """A whole number and a fraction less than 1, in either order, written as one mixed number."""
    w, frac = (a, b) if _is_whole(a) else (b, a)
    ww, _, _ = _form(w)
    fw, n, d = _form(frac)
    if fw or _is_whole(frac) or not 0 < n < d:
        raise ValueError(frac)
    return f"{ww} {n}/{d}"


def _split(v):
    """A mixed number as [its whole part, its fraction part]."""
    w, n, d = _form(v)
    if w == 0 or n == 0 or not n < d:
        raise ValueError(v)
    return [w, f"{n}/{d}"]


def _run(xs=None, x=None):
    v = xs if xs is not None else x
    if isinstance(v, str):
        return _split(v)
    if isinstance(v, list) and len(v) == 1:
        return _split(v[0])
    if isinstance(v, list) and len(v) == 2:
        return _join(*v)
    raise ValueError(v)


def _same(v):
    """A mixed number or a [whole, fraction] list by its numbers as written (no simplifying)."""
    if isinstance(v, list):
        return ["parts", [list(_form(p)) for p in v]]
    return ["mixed", list(_form(v))]


RULES = {
    "mixed_notation": {
        "result": {
            "words": "a whole number and a fraction less than 1 that are added, in either order, written as one "
                     "mixed number: the whole number, then the fraction as it is; or, the other way, a mixed number "
                     "written as its whole part and its fraction part",
            "run": _run,
            "same": _same,
        },
    },
}
