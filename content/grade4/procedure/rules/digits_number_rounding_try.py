"""Grade 4: digits_number_rounding_try's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Rounding is to the nearest u, halfway rounding up. A range of whole
numbers is written [least, greatest]. A number "made of the digits" uses each given digit at most once (all of them,
unless the problem says how many to choose) and doesn't start with 0. A place's digit step gives the digit, or null
where no unused digit can go there.
"""
from collections import Counter as _Counter


def _round(n, u):
    return (n + u // 2) // u * u


def _made_of(n, digits, choose=None):
    s = str(n)
    if len(s) != (choose if choose is not None else len(digits)):
        return False
    return not (_Counter(int(c) for c in s) - _Counter(digits))


def _range(t, u):
    return [max(0, t - u // 2), t + u // 2 - 1]


def _irange(lo, hi):
    n = lo
    while n <= hi:
        yield n
        n += 1


def _fits(prefix, lo, hi):
    """whether some number from lo to hi (no greatest where hi is None) begins with the digits of prefix."""
    if prefix and prefix[0] == 0:
        return False
    for length in {len(str(lo)), len(str(hi)) if hi is not None else len(str(lo))}:
        k = length - len(prefix)
        if k < 0:
            continue
        p = int("".join(map(str, prefix)))
        least, most = p * 10 ** k, (p + 1) * 10 ** k - 1
        if most >= lo and (hi is None or least <= hi):
            return True
    return False


def _next_digit(result, digits, placed, range=None, low=None):
    unused = list((_Counter(digits) - _Counter(placed)).elements())
    if range is None and low is None:
        return result in unused
    lo, hi = range if range is not None else (low, None)

    def ok(d):
        return _fits(list(placed) + [d], lo, hi)
    if result is None:
        return not any(ok(d) for d in set(unused))
    return result in unused and ok(result)


def _result_check(result, digits, t, u, which, choose=None):
    ok = [n for n in _irange(*_range(t, u)) if _made_of(n, digits, choose)]
    if which == "least":
        return bool(ok) and result == min(ok)
    if which == "greatest":
        return bool(ok) and result == max(ok)
    return result in ok


def _keep(n, range=None, u=None):
    if range is not None and not range[0] <= n <= range[1]:
        return None
    return n


RULES = {
    "digits_number_rounding_try": {
        "result": {
            "words": "any number made of the digits that rounds to t at the nearest u",
            "check": _result_check,
            "takes": lambda digits, t, u, which, choose=None: which == "any",
        },
        "pick_number": {
            "words": "a number made of the given count of the digits, each used at most once, not starting with 0",
            "check": lambda result, digits, choose, t: isinstance(result, int) and _made_of(result, digits, choose),
        },
        "range": {
            "words": "the whole numbers that round to t at the nearest u: from t less half of u up to one less than "
                     "t plus half of u",
            "run": _range,
        },
        "keep": {
            "words": "the number, kept as the answer once it is seen to lie in the range of numbers that round to "
                     "the target; null if it doesn't",
            "run": _keep,
        },
    },
}
