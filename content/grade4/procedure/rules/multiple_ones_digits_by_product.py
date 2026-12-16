"""Grade 4: multiple_ones_digits_by_product's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Digits and multiples are lists of whole numbers.
"""


def _digits(k):
    """Every ones digit of a multiple of k: those of k, 2k, ... 10k, after which they repeat."""
    return sorted({k * i % 10 for i in range(1, 11)})


def _cycle(multiples):
    """The ones digits of the multiples in counting order, up to the first one that comes round again."""
    out = []
    for m in sorted(multiples):
        if m % 10 in out:
            return out
        out.append(m % 10)
    raise ValueError("the listed multiples don't come round to a repeated ones digit")


def _repeats(cycle, multiple):
    """The digits of the cycle, once it is shown to repeat: a multiple ending in 0 is reached, so the multiples
    after it add the same ones digits again."""
    if multiple % 10:
        raise ValueError(multiple)
    return sorted(set(cycle))


def _same_set(v):
    return sorted(set(v))


RULES = {
    "multiple_ones_digits_by_product": {
        "result": {
            "words": "every digit that is the ones digit of some multiple of k, each once, in any order",
            "run": lambda k: _digits(k),
            "same": _same_set,
        },
        "cycle": {
            "words": "the ones digits of the listed multiples in counting order, up to the first digit that comes "
                     "round again",
            "run": _cycle,
        },
        "repeats": {
            "words": "since a multiple whose ones digit is 0 is reached, each later multiple's ones digit is one the "
                     "cycle already has: the cycle's digits, each once, in any order",
            "run": _repeats,
            "same": _same_set,
        },
    },
}
