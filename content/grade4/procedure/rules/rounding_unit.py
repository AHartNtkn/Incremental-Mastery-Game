"""Grade 4: rounding_unit's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers and place-value units are numbers (a unit by its value,
10000 for ten thousands).
"""


def _whole(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError(n)
    return n


def _is_unit(u):
    if not isinstance(u, int) or isinstance(u, bool) or u < 1:
        return False
    while u % 10 == 0:
        u //= 10
    return u == 1


def _check(result, n, t):
    """Any place-value unit at which n rounds to t (half-way rounding up) is right; where t is 0 there are
    infinitely many, all from some unit up, and any of them is right."""
    return _is_unit(result) and (2 * _whole(n) + result) // (2 * result) * result == _whole(t)


def _confirm(rounded, t, u):
    if rounded != t:
        raise ValueError((rounded, t))
    return u


RULES = {
    "rounding_unit": {
        "result": {
            "words": "a place-value unit at which the number, rounded to the nearest multiple of it (half-way rounds "
                     "up), gives the rounded value; where several do, any of them",
            "check": _check,
        },
        "confirm": {
            "words": "the unit tried, where the number rounded at it equals the rounded value given",
            "run": _confirm,
        },
    },
}
