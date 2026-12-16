"""Grade 4: rect_side_from_area_times's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Lengths and areas are plain numbers (the givens fix their units). A
step that only sets up a calculation for a later step produces the list of values that calculation works on.
"""
from fractions import Fraction as _F


def _out(q):
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _side(A, k, side):
    if A <= 0 or k <= 0 or side <= 0:
        raise ValueError("areas, sides and k are positive")
    return _out(_F(A) / k / side)


RULES = {
    "rect_side_from_area_times": {
        "result": {
            "words": "the rectangle's other side: its area is A divided by k, and the other side is that area "
                     "divided by the given side",
            "run": _side,
        },
        "area_setup": {
            "words": "A and k, the two numbers to divide to find the rectangle's area (or the product and the known "
                     "factor of area × k = A), in that order",
            "run": lambda A, k: [A, k],
        },
        "area": {
            "words": "the rectangle's area: A divided by k",
            "run": lambda A, k: _out(_F(A) / k),
        },
        "side_setup": {
            "words": "the rectangle's area and its given side, the two numbers to divide to find the other side (or "
                     "the product and the known factor of area = side × other side), in that order",
            "run": lambda area, side: [area, side],
        },
    },
}
