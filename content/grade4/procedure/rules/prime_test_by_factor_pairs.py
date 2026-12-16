"""Grade 4: prime_test_by_factor_pairs's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whether a number is prime or composite is written "prime" or
"composite"; a factor pair is [a, b] with a × b the number.
"""


def _result(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        raise ValueError(n)
    return "prime" if all(n % d for d in range(2, n)) else "composite"


def _decide(pairs):
    if not isinstance(pairs, list) or not pairs:
        raise ValueError(pairs)
    return "prime" if len(pairs) == 1 else "composite"


RULES = {
    "prime_test_by_factor_pairs": {
        "result": {
            "words": "prime if the number's only factors are 1 and itself, composite if it has any other factor",
            "run": _result,
        },
        "decide": {
            "words": "from every factor pair of the number: prime if there is just one pair (1 and the number), "
                     "composite if there is more than one",
            "run": _decide,
        },
    },
}
