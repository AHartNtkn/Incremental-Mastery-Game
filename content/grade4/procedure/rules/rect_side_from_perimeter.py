"""Grade 4: rect_side_from_perimeter's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Lengths are plain numbers (the givens fix their unit). Every step of the
skill's solution is in the base or uses another skill whole, so it has only "result".
"""
from fractions import Fraction as _F


def _width(P, l):
    if l <= 0 or P <= 2 * l:
        raise ValueError("no rectangle has this perimeter and length")
    w = _F(P - 2 * l, 2)
    return int(w) if w.denominator == 1 else f"{w.numerator}/{w.denominator}"


RULES = {
    "rect_side_from_perimeter": {
        "result": {
            "words": "the width: what is left of the perimeter once the two lengths are taken from it, halved",
            "run": _width,
        },
    },
}
