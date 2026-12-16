"""Grade 4: digit_value's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The digit in its place is written as an amount of that place's unit,
the way the problems' givens write counts of units: {unit's value: count}, such as {"1000": 4} for 4 thousands.
"""


def _places_of(n, g):
    """the place values where digit g stands in n."""
    s = str(n)
    return [10 ** (len(s) - 1 - i) for i, ch in enumerate(s) if ch == str(g)]


def _amount_check(result, n, g):
    if not (isinstance(result, dict) and len(result) == 1):
        return False
    (u, c), = result.items()
    return c == g and u.isdigit() and int(u) in _places_of(n, g)


RULES = {
    "digit_value": {
        "result": {
            "words": "what the digit g is worth where it stands in n: g times its place's value (where g stands "
                     "in more than one place, its value in any one of them)",
            "check": lambda result, n, g: result in [g * p for p in _places_of(n, g)],
        },
        "digit_amount": {
            "words": "the place where g stands in n, written as g of that place's unit (where g stands in more "
                     "than one place, any one of them)",
            "check": _amount_check,
        },
    },
}
