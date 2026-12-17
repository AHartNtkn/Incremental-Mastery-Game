"""Grade 4: divides_test's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. k is the number tested as a factor, n the number it may divide; a
division's result is [quotient, remainder], as divide gives it; a number written as a product is the list of its
factors. The method finds how n stands to k by dividing, by a multiplication fact, by taking multiples of k away
or by writing n as a product with k as a factor, and reads the answer from that.
"""


def _whole(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _from_factors(factors):
    if len(factors) < 2 or not all(_whole(f) and f >= 1 for f in factors):
        raise ValueError("not a product of whole numbers")
    return True


def _split(result, n):
    return (isinstance(result, list) and len(result) == 2 and all(_whole(f) and f >= 1 for f in result)
            and result[0] * result[1] == n)


def _left_less(left, k):
    if not 0 <= left < k:
        raise ValueError("another k can still be taken away")
    return left == 0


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
        "left_less": {
            "words": "from what is left once multiples of the tested number are taken away from the number, less "
                     "than the tested number: true when nothing is left, false when something is",
            "run": _left_less,
        },
        "split": {
            "words": "the number written as a product of two whole numbers (any such pair, in either order)",
            "check": _split,
        },
    },
}
