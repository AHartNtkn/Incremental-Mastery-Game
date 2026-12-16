"""Grade 4: whole_order's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The numbers are a list; the order is named in words ("ascending",
"descending", "least to greatest", ...). A place is written as its value (100 for hundreds).
"""

_DOWN = {"descending", "decreasing", "greatest to least", "largest to smallest", "down"}
_UP = {"ascending", "increasing", "least to greatest", "smallest to largest", "up"}


def _nums(ns):
    if not isinstance(ns, list) or not all(isinstance(n, int) and not isinstance(n, bool) and n >= 0 for n in ns):
        raise ValueError(ns)
    return ns


def _order(ns, order):
    o = str(order).strip().lower()
    if o not in _DOWN | _UP:
        raise ValueError(order)
    return sorted(_nums(ns), reverse=o in _DOWN)


def _place(ns):
    """The value of the largest place where the numbers' digits are not all the same (a missing digit is 0)."""
    ns = _nums(ns)
    if len(set(ns)) < 2:
        raise ValueError("no place differs")
    p = 1
    while p * 10 <= max(ns):
        p *= 10
    while len({n // p % 10 for n in ns}) == 1:
        p //= 10
    return p


RULES = {
    "whole_order": {
        "result": {
            "words": "every one of the numbers, each listed once, in the order asked; equal numbers may stand in "
                     "either order",
            "run": _order,
        },
        "place": {
            "words": "the place to compare: going from the largest place down, the first place where the numbers' "
                     "digits are not all the same (a number with no digit at a place has 0 there)",
            "run": _place,
        },
        "order": {
            "words": "the numbers in the order asked, by their digits at the largest place where they differ (and, "
                     "among those that tie there, at the next place where they differ)",
            "run": _order,
        },
    },
}
