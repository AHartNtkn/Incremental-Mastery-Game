"""Grade 4: times_as_many_find_k's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers; an amount whose unit the givens fix is a
plain number; a list of multiples counted up to the second amount is a list of numbers.
"""


def _times(a, b):
    if a <= 0 or b % a:
        raise ValueError("the second amount isn't a multiple of the first")
    return b // a


RULES = {
    "times_as_many_find_k": {
        "result": {
            "words": "how many times the first amount the second is: the whole number that, times the first, makes "
                     "the second",
            "run": _times,
        },
        "count": {
            "words": "the multiples of the first amount counted up to the second, listed: how many there are",
            "run": lambda multiples: len(multiples),
        },
    },
}
