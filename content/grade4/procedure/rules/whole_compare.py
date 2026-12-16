"""Grade 4: whole_compare's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A comparison is "<", "=" or ">", read as a against b. A number may be
given as itself or in expanded form, the list of its terms ([40000, 3000, 20, 1]); a place is written as its value
(1000 for thousands).
"""


def _num(v):
    if isinstance(v, list):
        if not v or not all(isinstance(t, int) and not isinstance(t, bool) for t in v):
            raise ValueError(v)
        return sum(v)
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ValueError(v)
    return v


def _compare(a, b):
    a, b = _num(a), _num(b)
    return "<" if a < b else ">" if a > b else "="


def _place(a, b):
    """The value of the largest place where the two numbers' digits differ (a missing digit is 0)."""
    a, b = _num(a), _num(b)
    if a == b:
        raise ValueError("no place differs")
    p = 1
    while p * 10 <= max(a, b):
        p *= 10
    while a // p % 10 == b // p % 10:
        p //= 10
    return p


def _top_place(n):
    """The value of the number's largest place."""
    n = _num(n)
    if n == 0:
        raise ValueError(n)
    p = 1
    while p * 10 <= n:
        p *= 10
    return p


RULES = {
    "whole_compare": {
        "result": {
            "words": "which is greater (a against b), or that they are equal",
            "run": _compare,
        },
        "place": {
            "words": "the place to compare: going from the largest place down, the first place where the two numbers' "
                     "digits differ (a number with no digit at a place has 0 there)",
            "run": _place,
        },
        "top_place": {
            "words": "the number's largest place: the place of its first digit",
            "run": _top_place,
        },
        "compare": {
            "words": "which is greater (a against b), or that they are equal: decided by the digits at the largest "
                     "place where they differ, the number with the greater digit there being greater",
            "run": _compare,
        },
    },
}
