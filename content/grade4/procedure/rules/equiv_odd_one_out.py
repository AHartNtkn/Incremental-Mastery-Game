"""Grade 4: equiv_odd_one_out's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", as the problems write it. The odd one out
is the option picked, written as that fraction; how it is known is shown by the steps before (the others written
with one denominator, equal; equiv_with_denominator).
"""
import re as _re


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(f"not a fraction: {x!r}")
    return int(m[1]), int(m[2])


def _odd(xs):
    fs = [_frac(x) for x in xs]
    odd = [i for i, (n, d) in enumerate(fs)
           if sum(1 for a, b in fs if a * d == n * b) == 1]
    if len(fs) < 3 or len(odd) != 1 or any(fs[i][0] * fs[j][1] != fs[j][0] * fs[i][1]
                                           for i in range(len(fs)) for j in range(len(fs)) if odd[0] not in (i, j)):
        raise ValueError("not a list where all but one are equal")
    return xs[odd[0]]


RULES = {
    "equiv_odd_one_out": {
        "result": {
            "words": "the one fraction whose value differs from the value all the others share",
            "run": _odd,
            "same": _frac,
        },
        "pick": {
            "words": "with the others shown equal (written with one denominator), the one fraction whose value is "
                     "not theirs",
            "run": _odd,
            "same": _frac,
        },
    },
}
