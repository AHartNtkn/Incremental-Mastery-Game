"""Grade 4: frac_compare's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3. frac_compare is the question its methods answer (labels.json method_of): a step that uses it names
the question, so only its result is ruled here. Numbers are written the way the problems' givens are: a whole number
as a number or "7", a fraction "7/12", a mixed number "4 4/10". A comparison is written "<", "=" or ">", read as the
first number against the second.
"""
from fractions import Fraction as _F


def _q(v):
    """A whole number, fraction or mixed number, as written, as an exact number."""
    if isinstance(v, bool) or not isinstance(v, (int, str)):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    parts = v.split()
    if len(parts) == 2 and "/" not in parts[0] and "/" in parts[1]:
        return int(parts[0]) + _F(parts[1])
    if len(parts) != 1:
        raise ValueError(v)
    return _F(parts[0])


def _cmp(a, b):
    return "<" if a < b else ">" if a > b else "="


RULES = {
    "frac_compare": {
        "result": {
            "words": "how x compares with y: \"<\" when x is less, \">\" when x is greater, \"=\" when they are the "
                     "same number",
            "run": lambda x, y: _cmp(_q(x), _q(y)),
        },
    },
}
