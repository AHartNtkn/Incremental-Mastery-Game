"""Grade 4: mixed_sub's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: whole numbers as
numbers (a whole number a given writes as a string, such as "3", is the same number), fractions and mixed numbers
as strings ("3/4", "4 3/4"); a step that only sets up a later subtraction gives the list of what it works on.

The method: take away the subtrahend's whole part, then its fraction part, renaming one whole of what is left as a
fraction first where its fraction part is too small (that renaming is the skill mixed_rename).
"""
import re
from fractions import Fraction as _F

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


def _value(v):
    w, n, d = _form(v)
    return w + _F(n, d)


def _written(w, n, d):
    if n == 0:
        return w
    return f"{n}/{d}" if w == 0 else f"{w} {n}/{d}"


def _common(x, y):
    """The denominator the two numbers share (a whole number takes the other's)."""
    (_, nx, dx), (_, ny, dy) = _form(x), _form(y)
    ds = {d for n, d in ((nx, dx), (ny, dy)) if n or d != 1}
    if len(ds) > 1:
        raise ValueError((x, y))
    return ds.pop() if ds else 1


def _difference(x, y):
    """x − y written with the denominator they share: a whole number, a fraction less than 1, or a mixed number."""
    d = _common(x, y)
    q = _value(x) - _value(y)
    if q < 0 or (q * d).denominator != 1:
        raise ValueError((x, y))
    w, n = divmod(int(q * d), d)
    return _written(w, n, d)


def _subtract(x, y):
    """Whole part from whole part and numerator from numerator, where x's parts are each at least y's."""
    d = _common(x, y)
    (wx, nx, _), (wy, ny, _) = _form(x), _form(y)
    if wx < wy or nx < ny:
        raise ValueError((x, y))
    return _written(wx - wy, nx - ny, d)


def _split(x, y):
    """[x, y's whole part, y's fraction part]: x − y set up as x less the whole part, then less the fraction part."""
    w, n, d = _form(y)
    if w == 0 or n == 0:
        raise ValueError(y)
    return [x, w, f"{n}/{d}"]


def _same_split(v):
    return [list(_form(p)) for p in v]


def _same_form(v):
    w, n, d = _form(v)
    return [w, n, d] if n else [w, 0, 1]


RULES = {
    "mixed_sub": {
        "result": {
            "words": "x minus y, for whole numbers, fractions and mixed numbers with one denominator (x at least y): "
                     "the difference, written with that denominator; any way of writing the same number counts",
            "run": _difference,
            "same": lambda v: str(_value(v)),
        },
        "split": {
            "words": "x minus a mixed number y set up as two takings-away: x, then y's whole part to take away first, "
                     "then y's fraction part to take away after",
            "run": _split,
            "same": _same_split,
        },
        "subtract": {
            "words": "y taken from x part by part, where x's whole part and the numerator of x's fraction part are "
                     "each at least y's: y's whole part taken from x's whole part, and y's numerator from x's over "
                     "the same denominator; a part that becomes 0 is not written",
            "run": _subtract,
            "same": _same_form,
        },
    },
}
