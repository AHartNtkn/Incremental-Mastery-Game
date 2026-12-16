"""Grade 4: rounding_test's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers; whether something holds is true or false.
"""


def _whole(n):
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError(n)
    return n


def _unit(t):
    """The largest place-value unit t is a multiple of (t not 0)."""
    u = 1
    while t % (10 * u) == 0:
        u *= 10
    return u


def _result(n, t):
    if _whole(t) == 0:
        return True  # every number rounds to 0 at a unit large enough
    u = _unit(t)
    return (2 * _whole(n) + u) // (2 * u) * u == t


RULES = {
    "rounding_test": {
        "result": {
            "words": "true if rounding the number to the nearest multiple of the value of the claimed value's lowest "
                     "nonzero place (half-way rounds up) gives the claimed value, else false (a claim of 0 is always "
                     "a rounding at a large enough unit)",
            "run": _result,
        },
        "compare": {
            "words": "true if the number's rounding equals the claimed value, else false",
            "run": lambda rounded, t: rounded == t,
        },
    },
}
