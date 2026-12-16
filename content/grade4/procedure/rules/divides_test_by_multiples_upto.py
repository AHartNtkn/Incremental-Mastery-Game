"""Grade 4: divides_test_by_multiples_upto's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. k is the number tested as a factor, n the number it may divide.
"""


def _among(multiples, n):
    if not multiples or max(multiples) < n:
        raise ValueError("the multiples don't reach the number")
    return n in multiples


RULES = {
    "divides_test_by_multiples_upto": {
        "result": {
            "words": "whether k is a factor of n: true when k times some whole number is n, false when not",
            "run": lambda k, n: n % k == 0,
        },
        "among": {
            "words": "whether the number is one of the tested number's multiples, listed up to at least the number",
            "run": _among,
        },
    },
}
