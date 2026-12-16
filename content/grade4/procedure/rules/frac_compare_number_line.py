"""Grade 4: frac_compare_number_line's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", a mixed number "w n/d"; a point on a
number line is written as the number it stands for; a comparison is "<", "=" or ">", from the first number named to
the second.
"""
import re
from fractions import Fraction as _F


def _q(v):
    """A whole number, fraction "n/d" or mixed number "w n/d" as an exact number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    s = str(v).strip()
    m = re.fullmatch(r"(\d+)(?:\s+(\d+)/(\d+))?", s) or re.fullmatch(r"()(\d+)/(\d+)", s)
    if not m:
        raise ValueError(v)
    w, n, d = m.groups()
    if n is None:
        return _F(int(w))
    if int(d) == 0:
        raise ValueError(v)
    return (int(w) if w else 0) + _F(int(n), int(d))


def _cmp(a, b):
    return "<" if a < b else ">" if a > b else "="


RULES = {
    "frac_compare_number_line": {
        "result": {
            "words": "which of the two numbers is greater, or that they are equal: the one whose point is farther "
                     "right on the number line is greater",
            "run": lambda x, y: _cmp(_q(x), _q(y)),
        },
        "order": {
            "words": "two numbers placed on one number line compare as their points: the point farther right is "
                     "the greater number, the same point an equal one",
            "run": lambda x_at, y_at: _cmp(_q(x_at), _q(y_at)),
        },
    },
}
