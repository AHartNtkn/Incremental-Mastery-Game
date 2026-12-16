"""Grade 4: rect_perimeter_from_area_side's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Lengths and areas are plain numbers (the givens fix their units). A step
that only sets up a calculation for a later step produces the list of values that calculation works on.
"""
from fractions import Fraction as _F


def _num(q):
    """An exact number as the problems write it: a whole number, else a fraction "n/d"."""
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _perimeter(A, side):
    if side <= 0 or A <= 0:
        raise ValueError("a rectangle's area and side are positive")
    return _num(2 * (side + _F(A) / side))


RULES = {
    "rect_perimeter_from_area_side": {
        "result": {
            "words": "the rectangle's perimeter: twice the sum of the given side and the other side, the other side "
                     "being the area divided by the given side",
            "run": _perimeter,
        },
        "other_side": {
            "words": "the area and the given side, the two numbers to divide to find the other side, in that order",
            "run": lambda A, side: [A, side],
        },
        "sides": {
            "words": "the given side and the other side, the two lengths whose sum, doubled, is the perimeter (in "
                     "either order)",
            "run": lambda side, other: [side, other],
            "same": sorted,
        },
    },
}
