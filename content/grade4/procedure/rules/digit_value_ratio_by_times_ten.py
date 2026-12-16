"""Grade 4: digit_value_ratio_by_times_ten's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. All of the skill's steps use other skills, so it has only its result. A
ratio that isn't whole is written as a fraction string, "1/10".
"""
from fractions import Fraction as _F


def _result(a, b, g):
    def place(n):
        s = str(n)
        (p,) = [10 ** (len(s) - 1 - i) for i, ch in enumerate(s) if ch == str(g)]
        return p
    q = _F(place(b), place(a))
    return q.numerator if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


RULES = {
    "digit_value_ratio_by_times_ten": {
        "result": {
            "words": "how many times the value of g in b is the value of g in a: the place value where it stands in "
                     "b divided by the place value where it stands in a",
            "run": _result,
        },
    },
}
