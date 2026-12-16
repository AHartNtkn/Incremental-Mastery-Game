"""Grade 4: greatest_multiple_below's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A list of multiples is a list of whole numbers.
"""


def _whole(*vs):
    for v in vs:
        if isinstance(v, bool) or not isinstance(v, int):
            raise ValueError(v)


def _result(k, n):
    _whole(k, n)
    if k < 1 or n <= k:
        raise ValueError((k, n))
    return k * ((n - 1) // k)


def _below(multiples, n):
    _whole(n, *multiples)
    under = [m for m in multiples if m < n]
    if not under:
        raise ValueError("no multiple below the bound")
    return max(under)


RULES = {
    "greatest_multiple_below": {
        "result": {
            "words": "the largest multiple of k that is less than n",
            "run": _result,
        },
        "below": {
            "words": "from a list of multiples, the largest one less than the bound",
            "run": _below,
        },
    },
}
