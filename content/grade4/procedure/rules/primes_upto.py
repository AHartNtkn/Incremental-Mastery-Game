"""Grade 4: primes_upto's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The method is the sieve on a chart of the numbers from 1 to the limit:
what is crossed off is written as the lists of numbers crossed off (each prime's list of multiples is the one its
multiples_upto step produces, the prime itself first); a set of numbers is a list in any order.
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, int):
        raise ValueError(v)
    return v


def _union(crossed):
    if not isinstance(crossed, list) or not all(isinstance(c, list) for c in crossed):
        raise ValueError(crossed)
    return {_whole(m) for c in crossed for m in c}


def _primes(n):
    return [p for p in range(2, _whole(n) + 1) if all(p % d for d in range(2, p))]


def _next(after, crossed):
    out = _union(crossed)
    m = max(_whole(after), 1) + 1
    while m in out:
        m += 1
    return m


def _already(p, last, crossed):
    if _whole(p) < 2 or _whole(last) % p:
        raise ValueError("last is not a multiple of p")
    out = _union(crossed)
    return all(m in out for m in range(2 * p, last + 1, p))


def _rest_already(after, crossed, n):
    out = _union(crossed)
    return all(m in out for p in range(_whole(after) + 1, _whole(n) + 1) for m in range(2 * p, n + 1, p))


def _rest(circled, crossed, n):
    out = _union(crossed)
    return sorted({_whole(c) for c in circled} | {m for m in range(2, _whole(n) + 1) if m not in out})


_set = lambda v: sorted(v) if isinstance(v, list) else v

RULES = {
    "primes_upto": {
        "result": {
            "words": "every prime number from 2 up to and including the limit, each once",
            "run": _primes,
            "same": _set,
        },
        "start": {
            "words": "the numbers set aside before the sieve starts: 1, which has only one factor and so is not "
                     "prime",
            "run": lambda n: [1] if _whole(n) >= 1 else [],
        },
        "next": {
            "words": "the next prime: the least whole number greater than the last one circled (1 at the start) that "
                     "is in none of the lists crossed off",
            "run": _next,
        },
        "already": {
            "words": "whether every multiple of p from 2 × p up to its multiple last is already in a list crossed "
                     "off (true or false)",
            "run": _already,
        },
        "rest_already": {
            "words": "whether, for every number greater than after and up to the limit, each of its multiples from "
                     "twice it up to the limit is already in a list crossed off (true or false)",
            "run": _rest_already,
        },
        "rest": {
            "words": "the primes read off the chart: the numbers circled, and every number from 2 up to the limit "
                     "that is in none of the lists crossed off",
            "run": _rest,
            "same": _set,
        },
    },
}
