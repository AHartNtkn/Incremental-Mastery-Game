"""Grade 4: divide's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount of one place-value unit is a record keyed by the unit's value
({"10": 24} is 24 tens), the way the subject's `counts` givens are; the divisor is a whole number.
"""


def _one(counts):
    """The unit and count of an amount of one place-value unit."""
    if len(counts) != 1:
        raise ValueError("not an amount of one unit")
    (k, c), = counts.items()
    return k, c


def _result(a=None, b=None, p=None, t=None, x=None):
    """The givens as the skill's problems name them: a ÷ b; t ÷ x (how many groups of x make t); p ÷ a (the
    unknown factor of a product p with a)."""
    if t is not None and x is not None and a is None and b is None and p is None:
        n, d = t, x
    elif p is not None and a is not None and b is None and t is None and x is None:
        n, d = p, a
    elif a is not None and b is not None and p is None and t is None and x is None:
        n, d = a, b
    else:
        raise ValueError("not a dividend and a divisor")
    return [n // d, n % d]


def _quotient_digit(counts, b):
    k, c = _one(counts)
    if c >= 10 * b:
        raise ValueError("more than one digit's worth")
    return {k: c // b}


def _regroup(left, next):
    kl, cl = _one(left)
    kn, cn = _one(next)
    if int(kl) != 10 * int(kn):
        raise ValueError("next is not the place just smaller")
    return {kn: 10 * cl + cn}


def _left(amount, used):
    ka, ca = _one(amount)
    ku, cu = _one(used)
    if ka != ku or cu > ca:
        raise ValueError("not a part of the amount")
    return {ka: ca - cu}


def _split_multiple(counts, b):
    k, c = _one(counts)
    return [{k: c - c % b}, {k: c % b}]


RULES = {
    "divide": {
        "result": {
            "words": "the dividend divided by the divisor: the whole-number quotient and the remainder, the "
                     "remainder less than the divisor; a quotient alone means a remainder of 0",
            "run": _result,
            "same": lambda v: v if isinstance(v, list) else [v, 0],
        },
        "quotient_digit": {
            "words": "the quotient's digit in one place: the greatest count of that place's unit that, times the "
                     "divisor, is at most the count there (0 when the count is less than the divisor)",
            "run": _quotient_digit,
        },
        "regroup": {
            "words": "what is left in one place, changed into units of the place just smaller and joined with that "
                     "place's count: one count of the smaller unit",
            "run": _regroup,
        },
        "left": {
            "words": "what is left in a place: the count there less the count used by the quotient's digit, in the "
                     "same unit",
            "run": _left,
        },
        "split_multiple": {
            "words": "a count of one unit split into the greatest multiple of the divisor it holds and what is left, "
                     "both in the same unit",
            "run": _split_multiple,
        },
    },
}
