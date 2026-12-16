"""Grade 4: rect_side_from_perimeter_by_unit_times_digit's step rules (P step 3, "Each step's rule"; format and
checker in procedure/rules.py).

Written by job 3 from the divided solutions. Lengths are plain numbers (the givens fix their unit). A step that only
sets up a calculation for later steps produces the list of values those calculations work on.
"""
from fractions import Fraction as _F


def _out(q):
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _width(P, l):
    if l <= 0 or P <= 2 * l:
        raise ValueError("no rectangle has this perimeter and length")
    return _out(_F(P - 2 * l, 2))


def _rest(total, known):
    if known >= total:
        raise ValueError("the known part is not less than the total")
    return total - known


RULES = {
    "rect_side_from_perimeter_by_unit_times_digit": {
        "result": {
            "words": "the width: what is left of the perimeter once the two lengths are taken from it, halved",
            "run": _width,
        },
        "setup": {
            "words": "perimeter = 2 × length + 2 × width, with the length written in: the perimeter, then 2 and the "
                     "length, the two numbers to multiply, [perimeter, 2, length]",
            "run": lambda P, l: [P, 2, l],
        },
        "rest": {
            "words": "the perimeter and the two lengths together: the two widths together, the perimeter less the "
                     "two lengths",
            "run": _rest,
        },
        "half": {
            "words": "the two widths together: one width, half of them",
            "run": lambda both: _out(_F(both, 2)),
        },
    },
}
