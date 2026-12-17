"""Grade 4: rect_side_from_perimeter_half_first's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The method halves the perimeter, which gives one length and one width
together, and takes the length from that; both steps use another skill whole, so it has only "result". Lengths are
plain numbers (the givens fix their unit).
"""
from fractions import Fraction as _F


def _width(P, l):
    if l <= 0 or P <= 2 * l:
        raise ValueError("no rectangle has this perimeter and length")
    w = _F(P, 2) - l
    return int(w) if w.denominator == 1 else f"{w.numerator}/{w.denominator}"


RULES = {
    "rect_side_from_perimeter_half_first": {
        "result": {
            "words": "the width: half the perimeter (one length and one width together) less the length",
            "run": _width,
        },
    },
}
