"""Grade 4: count_multiples_upto's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions.
"""


def _how_many(k, n):
    if k < 1 or n < 0:
        raise ValueError("not a number of 1 or more and a limit")
    return n // k


def _count(multiples):
    if len(set(multiples)) != len(multiples):
        raise ValueError("a multiple listed twice")
    return len(multiples)


RULES = {
    "count_multiples_upto": {
        "result": {
            "words": "how many multiples of the number are at most the limit: the limit divided by the number, "
                     "without the remainder",
            "run": _how_many,
        },
        "count": {
            "words": "how many multiples are in the list of the number's multiples up to the limit",
            "run": _count,
        },
    },
}
