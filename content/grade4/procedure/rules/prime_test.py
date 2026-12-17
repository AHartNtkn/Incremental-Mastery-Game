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


def _decide(n=None, factors=None, pairs=None):
    """From factors of the number found, listed singly (factors) or in factor pairs (pairs), or both; n is the number
    where the step works on it, else the greatest factor found (the factors are then all of them or the test can't
    end in prime)."""
    fs = []
    if factors is not None:
        if not isinstance(factors, list):
            raise ValueError(factors)
        fs += factors
    if pairs is not None:
        if not isinstance(pairs, list) or not all(isinstance(q, list) and len(q) == 2 for q in pairs):
            raise ValueError(pairs)
        fs += [f for q in pairs for f in q]
    if not fs:
        raise ValueError("no factors found")
    fs = {_whole(f) for f in fs}
    n = max(fs) if n is None else _whole(n)
    if n < 2 or any(f < 1 or n % f for f in fs):
        raise ValueError("not a factor")
    if pairs is not None and any(_whole(a) * _whole(b) != n for a, b in pairs):
        raise ValueError("not a factor pair")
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
            "words": "from factors of the number found, listed singly or in factor pairs: composite if any of them is neither 1 nor the number; prime "
                     "if they are every factor of the number and are only 1 and the number",
            "run": _decide,
        },
    },
}
