"""Grade 4: prime_test's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Whether a number is prime or composite is written "prime" or
"composite".
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, int):
        raise ValueError(v)
    return v


def _result(n):
    if _whole(n) < 2:
        raise ValueError("neither prime nor composite")
    return "prime" if all(n % d for d in range(2, n)) else "composite"


def _decide(n, factors):
    if _whole(n) < 2 or not isinstance(factors, list):
        raise ValueError(n)
    fs = {_whole(f) for f in factors}
    if any(n % f for f in fs):
        raise ValueError("not a factor")
    if any(1 < f < n for f in fs):
        return "composite"
    if fs >= {d for d in range(1, n + 1) if n % d == 0}:
        return "prime"
    raise ValueError("the factors found don't settle it")


RULES = {
    "prime_test": {
        "result": {
            "words": "prime if the number's only factors are 1 and itself, composite if it has any other factor",
            "run": _result,
        },
        "decide": {
            "words": "from factors of the number found: composite if any of them is neither 1 nor the number; prime "
                     "if they are every factor of the number and are only 1 and the number",
            "run": _decide,
        },
    },
}
