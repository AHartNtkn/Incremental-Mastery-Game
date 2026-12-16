"""Grade 4: perimeters_compare's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A rectangle is [length, width]; a comparison is "<", "=" or ">",
read as the first rectangle's perimeter against the second's.
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError(v)
    return v


def _cmp(x, y):
    return "<" if _whole(x) < _whole(y) else "=" if x == y else ">"


def _perimeter(r):
    if not isinstance(r, list) or len(r) != 2:
        raise ValueError(r)
    return 2 * (_whole(r[0]) + _whole(r[1]))


RULES = {
    "perimeters_compare": {
        "result": {
            "words": "the first rectangle's perimeter (twice its length plus twice its width) against the second's: "
                     "\"<\" if it is less, \"=\" if they are equal, \">\" if it is greater",
            "run": lambda r1, r2: _cmp(_perimeter(r1), _perimeter(r2)),
        },
        "compare": {
            "words": "the first perimeter against the second: \"<\" if it is less, \"=\" if they are equal, \">\" "
                     "if it is greater",
            "run": _cmp,
        },
        "by_difference": {
            "words": "from the second perimeter minus the first: \"<\" if that is more than 0 (the first is less), "
                     "\"=\" if it is 0, \">\" if it is less than 0",
            "run": lambda d: "<" if _whole(d) > 0 else "=" if d == 0 else ">",
        },
    },
}
