"""Grade 4: multiple_ones_digits's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Digits and multiples are lists of whole numbers.
"""


def _digits(k):
    """Every ones digit of a multiple of k: those of k, 2k, ... 10k, after which they repeat."""
    return sorted({k * i % 10 for i in range(1, 11)})


def _same_set(v):
    return sorted(set(v))


RULES = {
    "multiple_ones_digits": {
        "result": {
            "words": "every digit that is the ones digit of some multiple of k, each once, in any order",
            "run": lambda k: _digits(k),
            "same": _same_set,
        },
        "ones_digits": {
            "words": "the ones digit of each listed multiple, each digit once, in any order",
            "run": lambda multiples: _same_set(m % 10 for m in multiples),
            "same": _same_set,
        },
    },
}
