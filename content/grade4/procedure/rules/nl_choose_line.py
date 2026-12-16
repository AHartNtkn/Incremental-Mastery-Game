"""Grade 4: nl_choose_line's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number line from 0 to 1 cut into equal parts is written as its
number of parts; a unit fraction as "1/d".
"""


def _denominator(x):
    n, d = str(x).split("/")
    if int(n) != 1:
        raise ValueError(x)
    return int(d)


RULES = {
    "nl_choose_line": {
        "result": {
            "words": "every line whose parts can each be cut into the same number of equal smaller parts to make "
                     "parts the size of the unit fraction: the lines whose number of parts goes evenly into the "
                     "fraction's denominator; in any order",
            "run": lambda x, lines: sorted(n for n in lines if _denominator(x) % n == 0),
            "same": sorted,
        },
        "choose": {
            "words": "the lines whose number of parts goes evenly into the number of parts wanted, so that cutting "
                     "each of their parts into the same number of pieces makes it; in any order",
            "run": lambda lines, parts: sorted(n for n in lines if parts % n == 0),
            "same": sorted,
        },
    },
}
