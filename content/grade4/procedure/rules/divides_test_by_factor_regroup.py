"""Grade 4: divides_test_by_factor_regroup's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. k is the number tested as a factor, n the number it may divide; a
number written as a product is the list of its factors.
"""


def _whole(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _split(result, n):
    return (isinstance(result, list) and len(result) == 2 and all(_whole(f) and f >= 1 for f in result)
            and result[0] * result[1] == n)


def _from_factors(factors):
    if len(factors) < 2 or not all(_whole(f) and f >= 1 for f in factors):
        raise ValueError("not a product of whole numbers")
    return True


RULES = {
    "divides_test_by_factor_regroup": {
        "result": {
            "words": "whether k is a factor of n: true when k times some whole number is n, false when not",
            "run": lambda k, n: n % k == 0,
        },
        "split": {
            "words": "the number written as a product of two whole numbers (any such pair, in either order)",
            "check": _split,
        },
        "from_factors": {
            "words": "true: the number written as a product of whole numbers, the tested number one of them, has the "
                     "tested number as a factor",
            "run": _from_factors,
        },
    },
}
