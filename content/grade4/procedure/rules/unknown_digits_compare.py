"""Grade 4: unknown_digits_compare's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A number with an unknown digit is written as the problems write it, a
string with "_" for the digit ("380,_51"); the unknowns are independent, and a number's first digit is never 0. A
comparison is "<", "=" or ">", read as a against b, or "depends" where the unknown digits decide it. A place is
written as its value (1000 for thousands).
"""
import itertools


def _digits(x):
    s = str(x).replace(",", "").replace(" ", "")
    if not s or any(c not in "0123456789_" for c in s):
        raise ValueError(x)
    return s


def _values(x):
    s = _digits(x)
    holes = [i for i, c in enumerate(s) if c == "_"]
    out = set()
    for ds in itertools.product("0123456789", repeat=len(holes)):
        t = list(s)
        for i, d in zip(holes, ds):
            t[i] = d
        if len(t) > 1 and t[0] == "0":
            continue
        out.add(int("".join(t)))
    return out


def _sign(a, b):
    return "<" if a < b else ">" if a > b else "="


def _compare(a, b):
    signs = {_sign(x, y) for x in _values(a) for y in _values(b)}
    return signs.pop() if len(signs) == 1 else "depends"


def _place(a, b):
    """The value of the largest place where the two numbers don't show the same known digit."""
    sa, sb = _digits(a), _digits(b)
    n = max(len(sa), len(sb))
    sa, sb = sa.rjust(n, "0"), sb.rjust(n, "0")
    for i, (x, y) in enumerate(zip(sa, sb)):
        if x != y or x == "_":
            return 10 ** (n - 1 - i)
    return None


RULES = {
    "unknown_digits_compare": {
        "result": {
            "words": "which number is greater whatever its unknown digits are (a against b), or that it depends on "
                     "the digits",
            "run": _compare,
        },
        "place": {
            "words": "the place to compare: going from the largest place down, the first place where the two numbers "
                     "don't show the same known digit",
            "run": _place,
        },
        "compare": {
            "words": "at that place, two different known digits say which number is greater (a against b), whatever "
                     "the unknown digits; an unknown digit there leaves it to the digits, unless every value of it "
                     "gives the same answer",
            "run": _compare,
        },
    },
}
