"""Grade 4: divide_nearby_multiple's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. a written as b × (m − k) is the list [b, m, k]; a number written as
b × k is [b, k].
"""


def _split(d, b):
    if d % b:
        raise ValueError("the difference is not a multiple of b")
    return [b, d // b]


def _factor(R, factors):
    b, k = factors
    if R % b:
        raise ValueError("the round number is not a multiple of b")
    return [b, R // b, k]


def _read(factored, n):
    b, m, k = factored
    if m - k != n:
        raise ValueError("n is not the factor's difference")
    return n


def _takes(a, b):
    """a is a multiple of b a little below a round multiple R of b (b times a one-digit number times a power of ten,
    the power that of a's leading place): R − a less than one unit of the place below a's leading place."""
    if a % b or a < 10:
        return False
    p = 10 ** (len(str(a)) - 1)
    R = -(-a // (b * p)) * b * p
    return 0 < R - a < p // 10


def _result(a, b):
    if a % b:
        raise ValueError("b does not divide a")
    return a // b


RULES = {
    "divide_nearby_multiple": {
        "result": {
            "words": "a ÷ b",
            "run": _result,
            "takes": _takes,
            "same": lambda v: v[0] if isinstance(v, list) and len(v) == 2 and v[1] == 0 else v,
        },
        "split": {
            "words": "the difference between the round multiple and a, written as b times a number: [b, that number]",
            "run": _split,
        },
        "factor": {
            "words": "a written as the round multiple R less b × k, with both terms taken as b times something: "
                     "b × (R ÷ b − k), as [b, R ÷ b, k]",
            "run": _factor,
        },
        "read": {
            "words": "a is b times n, so a ÷ b is n",
            "run": _read,
        },
    },
}
