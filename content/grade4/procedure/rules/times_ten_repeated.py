"""Grade 4: times_ten_repeated's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3. The method multiplies by 100, 1,000 or 10,000 by writing that factor as tens and multiplying by 10
once for each, each time by times_ten, whose steps are labelled with that question. A whole number is a number; a
count of place-value units is a record keyed by each unit's value, {"100": 3, "10": 2}.
"""


def _power(b):
    """How many tens multiply to b (10, 100, 1,000, ...)."""
    if not isinstance(b, int) or isinstance(b, bool) or b < 10:
        raise ValueError(b)
    n = 0
    while b > 1:
        if b % 10:
            raise ValueError(b)
        b, n = b // 10, n + 1
    return n


def _value(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v
    if isinstance(v, dict) and all(isinstance(n, int) for n in v.values()):
        return sum(int(p) * n for p, n in v.items())
    raise ValueError(v)


def _amount(v):
    """The number a result stands for; a list is the result in parts (one per unit) and stands for their sum."""
    if isinstance(v, list):
        return sum(_amount(x) for x in v)
    return _value(v)


def _takes(a, b):
    _value(a)
    return _power(b) >= 2


def _result(a, b):
    if not _takes(a, b):
        raise ValueError("the factor is not 100, 1,000 or 10,000")
    return _value(a) * b


RULES = {
    "times_ten_repeated": {
        "result": {
            "words": "a whole number, or counts of place-value units, times 100, 1,000 or 10,000: the number they make, "
                     "that many times as large, written with digits or as counts of units, whole or in parts one per "
                     "unit",
            "run": _result,
            "same": _amount,
            "takes": _takes,
        },
        "split_power": {
            "words": "100, 1,000 or 10,000 written as a product of tens: one 10 for each zero",
            "run": lambda b: [10] * _power(b),
        },
    },
}
