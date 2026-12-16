"""Grade 4: division_claim_check's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The claim is a ÷ b = q R r; a division's result is [quotient,
remainder], as divide gives it.
"""


def _result(a, b, q, r):
    right = q * b + r == a and 0 <= r < b
    return [right, [a // b, a % b]]


RULES = {
    "division_claim_check": {
        "result": {
            "words": "whether the claim a ÷ b = q R r is right (q × b + r is a and r is less than b), and the right "
                     "quotient and remainder of a ÷ b",
            "run": _result,
        },
        "remainder_less": {
            "words": "whether the claimed remainder is less than the divisor; when it isn't, the division can go on "
                     "and the claim is wrong",
            "run": lambda r, b: r < b,
        },
        "add_groups": {
            "words": "the right quotient and remainder: the claimed quotient with the extra groups of the divisor "
                     "made from the claimed remainder added, and what is left of the remainder after them",
            "run": lambda extra, q: [q + extra[0], extra[1]],
        },
    },
}
