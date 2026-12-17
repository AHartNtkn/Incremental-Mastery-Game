"""Grade 4: divide_partial_quotients's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A division's result is [quotient, remainder], as divide gives it (a
quotient alone means a remainder of 0). A trial of the method is [count, count × divisor, how that product compares
with what is left]: the comparison is "<", "=" or ">".
"""


import re as _re

_PLACES = {"one": 1, "ten": 10, "hundred": 100, "thousand": 1000, "ten thousand": 10000,
           "hundred thousand": 100000, "million": 1000000}


def _count_unit(v):
    """(count, place value) of an amount; a whole number is a count of ones."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v, 1
    if isinstance(v, dict) and len(v) == 1:
        (u, c), = v.items()
        if int(u) not in _PLACES.values() or not isinstance(c, int):
            raise ValueError(v)
        return c, int(u)
    m = _re.fullmatch(r"\s*([\d,]+)\s+(.+?)s?\s*", v)
    if not m or m.group(2) not in _PLACES:
        raise ValueError(v)
    return int(m.group(1).replace(",", "")), _PLACES[m.group(2)]


def _amount(v):
    n, p = _count_unit(v)
    return n * p


def _largest_place_dividing(q):
    p = 1
    while q % (p * 10) == 0:
        p *= 10
    return p


def _bracket_check(result, a, b):
    """result is the quotient a ÷ b rounded down to some place: a multiple q of a place value p with
    b × q ≤ a < b × (q + p). Written as q, as a count of that place, or as the bracket [q, q + p]."""
    a = _amount(a)
    if not (isinstance(b, int) and 1 <= b <= 9):
        raise ValueError(b)
    if isinstance(result, list):
        q, hi = (_amount(x) for x in result)
        p = hi - q
        if p <= 0 or _largest_place_dividing(p) != p or q % p:
            return False
    elif isinstance(result, (str, dict)):
        n, p = _count_unit(result)
        q = n * p
    else:
        q = result
        if q == 0:
            return a < b
        p = _largest_place_dividing(q)
    return b * q <= a < b * (q + p)



def _cmp(x, y):
    return "<" if x < y else "=" if x == y else ">"


def _whole(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _try(result, b, left):
    """Any count may be tried; the trial is right when its product and comparison are."""
    if not (isinstance(result, list) and len(result) == 3):
        return False
    count, product, c = result
    return _whole(count) and count > 0 and product == count * b and c == _cmp(product, left)



def _remainder(left, taken, b=None):
    r = left - taken[1]
    if r < 0 or (b is not None and r >= b):
        raise ValueError("not the last multiple taken away")
    return r


def _finish(counts, left, b=None):
    if left < 0 or (b is not None and left >= b):
        raise ValueError("more multiples can still be taken away")
    return [sum(counts), left]


_qr = lambda v: v if isinstance(v, list) else [v, 0]

RULES = {
    "divide_partial_quotients": {
        "result": {
            "words": "the whole-number quotient of a ÷ b and the remainder, the remainder less than b; a quotient "
                     "alone means a remainder of 0",
            "run": lambda a, b: [a // b, a % b],
            "same": _qr,
        },
        "try": {
            "words": "a trial: a count of the divisor (any count), the divisor times that count, and how that product "
                     "compares with what is left (\"<\", \"=\" or \">\"); a product not more than what is left can be "
                     "taken away",
            "check": _try,
        },
        "chunk": {
            "words": "the count of the divisor to take away next: what is left divided by the divisor, rounded down "
                     "to some place (ones, tens, hundreds, ...): the multiple q of that place value p with b × q at "
                     "most what is left and b × (q + p) more than it",
            "check": _bracket_check,
        },
        "remainder": {
            "words": "what is left once the last product that fits is taken away: what was left less that product, "
                     "which is less than the divisor and is the remainder",
            "run": _remainder,
        },
        "finish": {
            "words": "the quotient and remainder: the counts of the divisor taken away, added, and what is left, once "
                     "what is left is less than the divisor",
            "run": _finish,
            "same": _qr,
        },
    },
}
