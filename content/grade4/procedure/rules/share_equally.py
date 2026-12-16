"""Grade 4: share_equally's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The skill's result is [size of each group, how many are left over]; a
size alone means none is left over. An amount of one place-value unit, or of any one unit of value, is a record
keyed by the unit's value ({"10": 4} is 4 tens, {"5": 2} is 2 fives).
"""
from fractions import Fraction as _F


def _num(q):
    return int(q) if q.denominator == 1 else q


def _one(amount):
    """(unit's value, count) of an amount of one unit."""
    if not isinstance(amount, dict) or len(amount) != 1:
        raise ValueError("not an amount of one unit")
    (u, c), = amount.items()
    if isinstance(c, bool) or not isinstance(c, int) or c < 0:
        raise ValueError(amount)
    return _F(u), c


def _value(amount):
    u, c = _one(amount)
    return u * c


def _key(u):
    return str(_num(u))


def _share(amount, k):
    u, c = _one(amount)
    return {_key(u): c // k}


def _change_check(result, amount):
    """The same value in one smaller unit, a whole count of it."""
    u, _ = _one(amount)
    v, _ = _one(result)
    return v < u and _value(result) == _value(amount)


def _join(parts):
    """The parts' values together, as a count of the smallest unit among them."""
    small = min(_one(p)[0] for p in parts)
    total = sum(_value(p) for p in parts)
    if (total / small).denominator != 1:
        raise ValueError(parts)
    return {_key(small): _num(total / small)}


def _estimate(t, k):
    """The smallest multiple of ten that, k times, is at least t, and what k groups of it make."""
    g = -(-t // (10 * k)) * 10
    return [g, g * k]


def _adjust(estimate, t):
    g, total = estimate
    if g <= 0 or total % g or total < t:
        raise ValueError(estimate)
    k = total // g
    q = g - -(-(total - t) // k)
    return [q, t - q * k]


def _pair(v):
    return v if isinstance(v, list) else [v, 0]


RULES = {
    "share_equally": {
        "result": {
            "words": "the total shared into the groups as equally as possible: the whole-number size of each group, "
                     "the greatest that the groups can all have, and what is left over, less than the number of groups",
            "run": lambda t, k: [t // k, t % k],
            "same": _pair,
        },
        "share": {
            "words": "an amount of one unit dealt out equally into the groups: how many of that unit each group gets, "
                     "the greatest count that every group can have",
            "run": _share,
        },
        "change": {
            "words": "an amount of one unit changed for the same value in a smaller unit, a whole count of it",
            "check": _change_check,
        },
        "join": {
            "words": "amounts of different units that one group got, put together: their value as a count of the "
                     "smallest of those units",
            "run": _join,
        },
        "combine": {
            "words": "what one group got of each unit, added: the size of each group, as a number (the value of every "
                     "part together)",
            "run": lambda parts: _num(sum(_value(p) for p in parts)),
            "same": _pair,
        },
        "estimate": {
            "words": "a round size to try for each group and what that many groups of it make: the smallest multiple "
                     "of ten whose number of groups make at least the total, and that many groups of it",
            "run": _estimate,
        },
        "adjust": {
            "words": "the tried size made smaller by the same amount in every group until the groups make no more "
                     "than the total: the size of each group, and what is left over",
            "run": _adjust,
        },
    },
}
