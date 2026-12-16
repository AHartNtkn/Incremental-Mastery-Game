"""Grade 4: divides_test_by_difference's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. k is the number tested as a factor, n the number it may divide.
"""


def _left_less(left, k):
    if not 0 <= left < k:
        raise ValueError("another k can still be taken away")
    return left == 0


RULES = {
    "divides_test_by_difference": {
        "result": {
            "words": "whether k is a factor of n: true when k times some whole number is n, false when not",
            "run": lambda k, n: n % k == 0,
        },
        "left_less": {
            "words": "from what is left once multiples of the tested number are taken away from the number, less "
                     "than the tested number: true when nothing is left, false when something is",
            "run": _left_less,
        },
    },
}
