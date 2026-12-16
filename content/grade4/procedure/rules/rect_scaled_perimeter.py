"""Grade 4: rect_scaled_perimeter's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Lengths are plain numbers (the givens fix their unit). Every step of the
skill's solutions is in the base or uses another skill whole, so it has only "result".
"""
from fractions import Fraction as _F


def _scaled(l, P, k):
    if l <= 0 or P <= 2 * l:
        raise ValueError("no rectangle has this length and perimeter")
    w = _F(P - 2 * l, 2)
    p = 2 * (k * l + k * w)
    return int(p) if p.denominator == 1 else f"{p.numerator}/{p.denominator}"


RULES = {
    "rect_scaled_perimeter": {
        "result": {
            "words": "the larger rectangle's perimeter: its length is k times the length, its width k times the "
                     "width the perimeter leaves (half of what is left once the two lengths are taken from it), and "
                     "its perimeter twice the sum of those two",
            "run": _scaled,
        },
    },
}
