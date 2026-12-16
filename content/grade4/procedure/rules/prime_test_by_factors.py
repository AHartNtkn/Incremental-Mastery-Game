"""Grade 4: prime_test_by_factors's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Whether a number is prime or composite is written "prime" or
"composite".
"""


def _result(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        raise ValueError(n)
    return "prime" if all(n % d for d in range(2, n)) else "composite"


def _decide(factors):
    if not isinstance(factors, list):
        raise ValueError(factors)
    k = len(set(factors))
    if k < 2:
        raise ValueError("a number greater than 1 has at least two factors")
    return "prime" if k == 2 else "composite"


RULES = {
    "prime_test_by_factors": {
        "result": {
            "words": "prime if the number's only factors are 1 and itself, composite if it has any other factor",
            "run": _result,
        },
        "decide": {
            "words": "from every factor of the number: prime if there are exactly two (1 and the number), "
                     "composite if there are more than two",
            "run": _decide,
        },
    },
}
