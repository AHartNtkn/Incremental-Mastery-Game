"""Grade 4: multiples_upto's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The multiples are a list of whole numbers.
"""


def _multiples(k, n):
    return [k * i for i in range(1, n // k + 1)]


def _same_set(v):
    return sorted(set(v))


RULES = {
    "multiples_upto": {
        "result": {
            "words": "every multiple of k from k itself up to and including the limit n: k times 1, 2, 3 and so on, "
                     "as long as the product is not more than n; each once, in any order",
            "run": lambda k, n: _multiples(k, n),
            "same": _same_set,
        },
        "last": {
            "words": "the last multiple to list: k times the greatest whole number that keeps the product not more "
                     "than the limit",
            "run": lambda k, n: n // k * k,
        },
        "collect": {
            "words": "the multiples found, listed together, each once, in any order",
            "run": lambda products: _same_set(products),
            "same": _same_set,
        },
    },
}
