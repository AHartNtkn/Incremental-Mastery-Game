"""Grade 4: primes_among's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The primes are a list of whole numbers in any order (an empty list
where none is prime); each number's test is a record keyed by the number, each value "prime" or "composite".
"""


def _is_prime(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        raise ValueError(n)
    return all(n % d for d in range(2, n))


def _keep(tests):
    if not isinstance(tests, dict) or any(v not in ("prime", "composite") for v in tests.values()):
        raise ValueError(tests)
    return [int(x) for x, v in tests.items() if v == "prime"]


RULES = {
    "primes_among": {
        "result": {
            "words": "every one of the numbers that is prime, each once (none, if none is)",
            "run": lambda xs: sorted({x for x in xs if _is_prime(x)}),
            "same": lambda v: sorted(v) if isinstance(v, list) else v,
        },
        "keep": {
            "words": "from whether each number is prime or composite: the numbers that are prime, each once (none, "
                     "if none is)",
            "run": _keep,
            "same": lambda v: sorted(v) if isinstance(v, list) else v,
        },
    },
}
