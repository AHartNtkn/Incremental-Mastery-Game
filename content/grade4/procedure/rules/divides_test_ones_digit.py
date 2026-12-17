"""Grade 4: divides_test_ones_digit's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. k is the number tested as a factor, n the number it may divide. The
method reads the answer from n's ones digit, which tells only for a k that divides 10.
"""


def _by_ones_digit(digit, k):
    if 10 % k:
        raise ValueError("the ones digit alone doesn't tell for this divisor")
    return digit % k == 0


RULES = {
    "divides_test_ones_digit": {
        "result": {
            "words": "whether k is a factor of n: true when k times some whole number is n, false when not",
            "run": lambda k, n: n % k == 0,
            "takes": lambda k, n: k in (1, 2, 5, 10),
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
    },
}
