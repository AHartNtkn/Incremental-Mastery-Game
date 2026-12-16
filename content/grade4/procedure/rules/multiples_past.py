"""Grade 4: multiples_past's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Counting by k until the count passes the limit n: the multiples are a
list of whole numbers. It differs from multiples_upto, which stops at the limit, by the one multiple after it, which
the solutions that use it need (the first multiple that is enough, or that shows n is passed without being reached).
"""


def _past(k, n):
    if any(isinstance(v, bool) or not isinstance(v, int) for v in (k, n)) or k < 1 or n < 0:
        raise ValueError((k, n))
    return [k * i for i in range(1, n // k + 2)]


def _same_set(v):
    return sorted(set(v))


RULES = {
    "multiples_past": {
        "result": {
            "words": "the multiples of k counted from k itself until one is more than the limit n: k times 1, 2, 3 "
                     "and so on, every product not more than n and then the first that is more; each once, in any "
                     "order",
            "run": _past,
            "same": _same_set,
        },
    },
}
