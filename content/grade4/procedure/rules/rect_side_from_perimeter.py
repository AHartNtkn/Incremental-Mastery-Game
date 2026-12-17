"""Grade 4: rect_side_from_perimeter's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The method takes the two lengths from the perimeter and halves what is
left; finding the two lengths together, taking them away and halving each use another skill whole. Lengths are plain
numbers (the givens fix their unit). A step that only sets up a calculation for later steps produces the list of
values those calculations work on.
"""
from fractions import Fraction as _F


def _width(P, l):
    if l <= 0 or P <= 2 * l:
        raise ValueError("no rectangle has this perimeter and length")
    w = _F(P - 2 * l, 2)
    return int(w) if w.denominator == 1 else f"{w.numerator}/{w.denominator}"


def _setup_ok(result, P, l):
    return result in ([P, l, l], [P, 2, l])


RULES = {
    "rect_side_from_perimeter": {
        "result": {
            "words": "the width: what is left of the perimeter once the two lengths are taken from it, halved",
            "run": _width,
        },
        "setup": {
            "words": "perimeter = two lengths + two widths, with the length written in: the perimeter, then the two "
                     "lengths to put together, written as the length twice or as 2 and the length to multiply",
            "check": _setup_ok,
        },
    },
}
