"""Grade 4: frac_compare_as_mixed's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the problems' givens are: a whole number as
a number or "7", a fraction "7/12", a mixed number "4 4/10". A comparison is written "<", "=" or ">", read as the
first number against the second (a against b; x against y).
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


def _parts(v):
    """(whole part, fractional part) of a number: its whole ones, and what is left beyond them (less than 1)."""
    q = _q(v)
    w = q.numerator // q.denominator
    return w, q - w


def _cmp(a, b):
    return "<" if a < b else ">" if a > b else "="


def _sign(c):
    if c not in ("<", "=", ">"):
        raise ValueError(c)
    return c


def _compare(a=None, b=None, wholes=None, parts=None, a_part=None, b_part=None):
    """a against b by their parts. wholes, where given, is how the whole parts compare ("<", "=" or ">") or the two
    whole parts; parts, where given, is how the fractional parts compare, or the two fractional parts renamed (equal
    to them); a_part and b_part are the fractional parts renamed. Without a and b, wholes and parts settle it."""
    if a is None or b is None:
        if a is not None or b is not None or wholes is None:
            raise ValueError((a, b, wholes))
        w = _cmp(*wholes) if isinstance(wholes, list) else _sign(wholes)
        return w if w != "=" else _sign(parts)
    (wa, fa), (wb, fb) = _parts(a), _parts(b)
    if isinstance(wholes, list):
        if wholes != [wa, wb]:
            raise ValueError(wholes)
    elif wholes is not None and _sign(wholes) != _cmp(wa, wb):
        raise ValueError(wholes)
    if wa != wb:
        return _cmp(wa, wb)
    if isinstance(parts, list):
        a_part, b_part = parts
        parts = None
    if a_part is not None and _q(a_part) != fa or b_part is not None and _q(b_part) != fb:
        raise ValueError((a_part, b_part))
    if parts is not None:
        return _sign(parts)
    return _cmp(fa, fb)


def _wholes(result, a, b):
    (wa, _), (wb, _) = _parts(a), _parts(b)
    return result == _cmp(wa, wb) or result == [wa, wb]


def _takes(x, y):
    return max(_q(x), _q(y)) >= 1


RULES = {
    "frac_compare_as_mixed": {
        "result": {
            "words": "how x compares with y: \"<\" when x is less, \">\" when x is greater, \"=\" when they are the "
                     "same number",
            "run": lambda x, y: _cmp(_q(x), _q(y)),
            "takes": _takes,
        },
        "wholes": {
            "words": "the whole parts of a and b (a whole number is its own whole part; a fraction's whole part is "
                     "the whole ones it holds): how they compare, \"<\", \"=\" or \">\", or the two whole parts in "
                     "that order",
            "check": _wholes,
        },
        "compare": {
            "words": "how a compares with b by their parts: where their whole parts differ, as the whole parts "
                     "compare; where the whole parts are equal, as the fractional parts compare (the parts beyond "
                     "the whole ones, as written or renamed). A step may work on the comparison of the whole parts "
                     "(wholes) or of the fractional parts (parts) found before, instead of finding it itself",
            "run": _compare,
        },
    },
}
