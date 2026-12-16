"""Grade 4: divide_by_parts's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions.
"""


def _part(part, b):
    if part % b:
        raise ValueError("the part is not a multiple of b")
    return part // b


def _qr(v):
    """A quotient alone, or [quotient, remainder]; a quotient alone has nothing left."""
    return list(v) if isinstance(v, list) else [v, 0]


RULES = {
    "divide_by_parts": {
        "result": {
            "words": "the whole-number quotient of a ÷ b and the remainder, less than b",
            "run": lambda a, b: [a // b, a % b],
            "same": _qr,
        },
        "part": {
            "words": "one part of the number, a multiple of b, divided by b: the number that b times makes the part",
            "run": _part,
        },
    },
}
