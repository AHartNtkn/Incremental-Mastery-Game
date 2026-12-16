"""Grade 4: square_side_from_perimeter_by_missing_factor's step rules (P step 3, "Each step's rule"; format and
checker in procedure/rules.py).

Written by job 3 from the divided solutions. The skill's own step sets up the unknown-factor problem for a later
step: [the perimeter, 4], the product and the known factor it works on.
"""
from fractions import Fraction as _F


def _num(q):
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


RULES = {
    "square_side_from_perimeter_by_missing_factor": {
        "result": {
            "words": "the length of one side of the square: the number that, times 4, makes the perimeter",
            "run": lambda P: _num(_F(P) / 4),
        },
        "setup": {
            "words": "a square's four sides are equal, so its perimeter is 4 times a side: the perimeter and 4, the "
                     "product and the known factor of the unknown-factor problem that gives a side",
            "run": lambda P: [P, 4],
        },
    },
}
