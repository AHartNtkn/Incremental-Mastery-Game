"""Grade 4: divides_test's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. k is the number tested as a factor, n the number it may divide; a
division's result is [quotient, remainder], as divide gives it; a number written as a product is the list of its
factors.
"""


def _whole(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _from_factors(factors):
    if len(factors) < 2 or not all(_whole(f) and f >= 1 for f in factors):
        raise ValueError("not a product of whole numbers")
    return True


def _by_ones_digit(digit, k):
    if 10 % k:
        raise ValueError("the ones digit alone doesn't tell for this divisor")
    return digit % k == 0


def _between(below, above, n):
    if not below <= n <= above:
        raise ValueError("n is not between them")
    return n in (below, above)


RULES = {
    "divides_test": {
        "result": {
            "words": "whether k is a factor of n: true when k times some whole number is n, false when not",
            "run": lambda k, n: n % k == 0,
        },
        "from_factors": {
            "words": "true: the number written as a product of whole numbers, the tested number one of them, has the "
                     "tested number as a factor",
            "run": _from_factors,
        },
        "from_quotient": {
            "words": "whether the number divided by the tested number leaves nothing: true when the remainder is 0, "
                     "false when not",
            "run": lambda division: division[1] == 0,
        },
        "ones_digit": {
            "words": "the number's ones digit",
            "run": lambda n: n % 10,
        },
        "by_ones_digit": {
            "words": "for a tested number that divides 10 (1, 2, 5 or 10), whether the ones digit is a multiple of it "
                     "(for 2: even; for 5: 0 or 5; for 10: 0), which tells whether it is a factor of the number",
            "run": _by_ones_digit,
        },
        "multiple_ones_digits": {
            "words": "the ones digits that the tested number's multiples end in, in any order",
            "run": lambda k: sorted({k * m % 10 for m in range(10)}),
            "same": sorted,
        },
        "digit_among": {
            "words": "for a tested number that divides 10, whether the number's ones digit is one of the ones digits "
                     "its multiples end in",
            "run": lambda digits, digit: digit in digits,
        },
        "between": {
            "words": "from two multiples of the tested number next to each other with the number from one to the "
                     "other: true when the number is one of them, false when it lies strictly between them",
            "run": _between,
        },
    },
}
