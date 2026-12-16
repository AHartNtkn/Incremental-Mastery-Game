"""Grade 4: times_as_many_less's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whole numbers are numbers. A step that writes the amount to take away
as a round number less a little gives the pair [round number, how much less].
"""


def _round(r, d):
    """Whether r is a round number above d: a multiple of 10 with only its first digit not 0, at least d."""
    s = str(r)
    return isinstance(r, int) and r >= d and r >= 10 and s[1:] == "0" * (len(s) - 1)


RULES = {
    "times_as_many_less": {
        "result": {
            "words": "k times the first amount, less the second amount",
            "run": lambda a, k, d: k * a - d,
        },
        "round_up": {
            "words": "the amount to take away written as a round number (only its first digit not 0) not less than "
                     "it, less how much the round number is over it: the pair [round number, how much over]",
            "check": lambda result, d: (isinstance(result, list) and len(result) == 2 and _round(result[0], d)
                                        and result[0] - result[1] == d),
        },
    },
}
