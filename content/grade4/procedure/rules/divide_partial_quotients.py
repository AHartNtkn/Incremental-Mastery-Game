"""Grade 4: divide_partial_quotients's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A division's result is [quotient, remainder], as divide gives it (a
quotient alone means a remainder of 0). A trial of the method is [count, count × divisor, how that product compares
with what is left]: the comparison is "<", "=" or ">".
"""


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


def _count(trial, b):
    """The count of a trial, written as a trial or as its product alone (then the divisor gives the count)."""
    if isinstance(trial, list):
        return trial[0]
    if b is None or trial % b:
        raise ValueError("a product alone needs the divisor")
    return trial // b


def _power_of_ten(n):
    while n > 1 and n % 10 == 0:
        n //= 10
    return n == 1


def _bracket(fits, over, b=None):
    lo, hi = _count(fits, b), _count(over, b)
    if isinstance(fits, list) and fits[2] == ">" or isinstance(over, list) and over[2] != ">":
        raise ValueError("the first trial must fit and the second must not")
    if hi <= lo or not _power_of_ten(hi - lo):
        raise ValueError("not two trials one unit apart")
    return lo


def _start_unit(a, b):
    if b > a:
        raise ValueError("less than one divisor in the number")
    u = 1
    while b * u * 10 <= a:
        u *= 10
    return u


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
        "bracket": {
            "words": "the part of the quotient found so far, from two trials one unit of counting apart (by hundreds, "
                     "tens or ones), the smaller fitting and the larger not: the smaller trial's count (from a product "
                     "alone, the product divided by the divisor)",
            "run": _bracket,
        },
        "start_unit": {
            "words": "the unit to count the divisor in first: the greatest of 1, 10, 100, 1,000 and so on whose "
                     "product with the divisor is not more than the number",
            "run": _start_unit,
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
