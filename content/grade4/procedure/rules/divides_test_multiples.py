"""Grade 4: divides_test_multiples' step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. k is the number tested as a factor, n the number it may divide. The
method finds multiples of k reaching n and sees whether n is one of them.
"""


def _among(multiples, n):
    if not multiples or max(multiples) < n:
        raise ValueError("the multiples don't reach the number")
    return n in multiples


def _between(below, above, n):
    if not below <= n <= above:
        raise ValueError("n is not between them")
    return n in (below, above)


RULES = {
    "divides_test_multiples": {
        "result": {
            "words": "whether k is a factor of n: true when k times some whole number is n, false when not",
            "run": lambda k, n: n % k == 0,
        },
        "among": {
            "words": "whether the number is one of the tested number's multiples, listed up to at least the number",
            "run": _among,
        },
        "between": {
            "words": "from two multiples of the tested number next to each other with the number from one to the "
                     "other: true when the number is one of them, false when it lies strictly between them",
            "run": _between,
        },
    },
}
