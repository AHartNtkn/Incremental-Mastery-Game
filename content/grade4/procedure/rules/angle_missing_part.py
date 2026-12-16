"""Grade 4: angle_missing_part's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Measures are in degrees: a whole number, or a fraction "a/b" or mixed
number "w a/b" where a share doesn't come out whole. A quotient found by division whole, written [quotient,
remainder], is the part's measure where the remainder is 0.
"""
from fractions import Fraction as _F


def _write(q):
    q = _F(q)
    if q.denominator == 1:
        return int(q)
    w, r = divmod(q.numerator, q.denominator)
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _rest(whole, known):
    r = whole - sum(known)
    if r <= 0:
        raise ValueError("the measured parts fill the whole")
    return r


def _share(total, n):
    if n < 1:
        raise ValueError("no parts to share among")
    return _write(_F(total) / n)


def _part(v):
    """A part's measure from a value: a quotient [q, 0] is q."""
    if isinstance(v, list) and len(v) == 2 and v[1] == 0:
        return v[0]
    return v


RULES = {
    "angle_missing_part": {
        "result": {
            "words": "the measure of one unknown part: what the measured parts leave of the whole angle, shared "
                     "equally among the unknown parts",
            "run": lambda whole, known=(), n=1: _share(_rest(whole, known), n),
            "same": _part,
        },
        "rest": {
            "words": "what the measured parts leave of the whole angle: the whole's measure less the measured parts' "
                     "measures; the unknown parts together",
            "run": _rest,
        },
        "known_total": {
            "words": "the measured parts' measures added together",
            "run": lambda known: sum(known),
        },
        "share": {
            "words": "the measure of each of n equal parts that together make the given measure: it divided by n",
            "run": _share,
        },
        "setup": {
            "words": "the division that gives each unknown part: [what the measured parts leave of the whole, the "
                     "number of unknown parts]",
            "run": lambda whole, known, n: [whole - sum(known), n],
        },
    },
}
