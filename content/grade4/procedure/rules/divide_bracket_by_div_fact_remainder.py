"""Grade 4: divide_bracket_by_div_fact_remainder's step rules (P step 3, "Each step's rule"; format and checker
in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is a whole number (a count of ones), or a count of one
place-value unit written the way the problems' givens write counts of units, as a record {unit's value: count} such as
{"100": 5} for 5 hundreds ("5 hundreds" is read too); a bracket is [lower, upper].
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


def _qr(v):
    """A quotient alone, or [quotient, remainder]; a quotient alone has nothing left."""
    return [_amount(x) for x in v] if isinstance(v, list) else [_amount(v), 0]


RULES = {
    "divide_bracket_by_div_fact_remainder": {
        "result": {
            "words": "the whole-number quotient of a ÷ b and the remainder, less than b",
            "run": lambda a, b: [a // b, a % b],
            "same": _qr,
        },
        "bracket": {
            "words": "the quotient of a ÷ b rounded down to some place (ones, tens, hundreds, ...): the multiple q of "
                     "that place value p with b × q at most a and b × (q + p) more than a, so that a lies between "
                     "those two multiples of b; written as q, as a count of that place, or as the bracket [q, q + p]",
            "check": _bracket_check,
        },
        "combine": {
            "words": "the quotient: the sum of the parts of the quotient found place by place",
            "run": lambda parts: sum(_amount(p) for p in parts),
            "same": _amount,
        },
    },
}
