"""Grade 4: rect_side_from_perimeter_by_divide's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Lengths are plain numbers (the givens fix their unit). A step that only
sets up a calculation for later steps produces the list of values those calculations work on.
"""
from fractions import Fraction as _F


def _width(P, l):
    if l <= 0 or P <= 2 * l:
        raise ValueError("no rectangle has this perimeter and length")
    w = _F(P - 2 * l, 2)
    return int(w) if w.denominator == 1 else f"{w.numerator}/{w.denominator}"


def _rest(total, known):
    if known >= total:
        raise ValueError("the known part is not less than the total")
    return total - known


RULES = {
    "rect_side_from_perimeter_by_divide": {
        "result": {
            "words": "the width: what is left of the perimeter once the two lengths are taken from it, halved",
            "run": _width,
        },
        "setup": {
            "words": "perimeter = two lengths + two widths, with the known side written in: the perimeter and the "
                     "known side twice, [perimeter, side, side]",
            "run": lambda P, l: [P, l, l],
        },
        "rest": {
            "words": "a total and the known part of it: the rest of the total (the side still unknown, or both of "
                     "them together), the total less the known part",
            "run": _rest,
        },
    },
}
