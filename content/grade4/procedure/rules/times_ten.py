"""Grade 4: times_ten's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A whole number is a number; a count of place-value units is a record
keyed by each unit's value, {"100": 3, "10": 2}; a unit named in words ("ten thousands") is the unit the givens name.
A step that splits 10, 100 or 1,000 into tens, or a number into its units each to be multiplied, gives the list of
what the later multiplications work on.
"""
import json as _json

_NAMES = ["one", "ten", "hundred", "thousand", "ten thousand", "hundred thousand", "million", "ten million",
          "hundred million", "billion"]


def _place(u):
    """The value of a place-value unit named in words, as the key of a record ("hundreds" -> "100")."""
    u = str(u).strip().lower()
    for name in (u, u[:-1] if u.endswith("s") else u):
        if name in _NAMES:
            return str(10 ** _NAMES.index(name))
    raise ValueError(f"not a place-value unit: {u!r}")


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


def _is_counts(v):
    return isinstance(v, dict) and all(isinstance(n, int) for n in v.values())


def _value(v):
    """The number a whole number or a record of unit counts stands for."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v
    if _is_counts(v):
        return sum(int(p) * n for p, n in v.items())
    raise ValueError(v)


def _shift(x, b=10):
    """x times b: a record of unit counts with each count moved to the place b times as large; a number times b."""
    _power(b)
    if _is_counts(x):
        return {str(int(p) * b): n for p, n in x.items()}
    return _value(x) * b


def _result(a=None, b=None, c=None, u=None, counts=None):
    if c is not None and u is not None:
        p = _place(u)
        return [{p: 10 * c}, {str(int(p) * 10): c}]
    if counts is not None:
        return 10 * _value(counts)
    if 10 in (a, b) or 100 in (a, b) or 1000 in (a, b) or 10000 in (a, b):
        return _value(a) * _value(b)
    raise ValueError("neither factor is 10, 100, 1,000 or 10,000")


def _same_result(v):
    """A pair of counts (a count written two ways) is kept as written; a single amount is the number it is."""
    if isinstance(v, list):
        return [{str(int(p)): n for p, n in r.items()} if _is_counts(r) else r for r in v]
    return _value(v)


RULES = {
    "times_ten": {
        "result": {
            "words": "a whole number times 10, 100, 1,000 or 10,000: each of its units moved to the place that "
                     "many times as large; counts of units times 10: the number they make, times 10, written with "
                     "digits; a count of one unit times 10: written both as ten times that count of the same unit and "
                     "as that count of the next larger unit",
            "run": _result,
            "same": _same_result,
        },
        "count_times": {
            "words": "10 times a count of one place-value unit, as a count of the same unit: the count times 10",
            "run": lambda c, u: {_place(u): 10 * c},
        },
        "shift": {
            "words": "a number, or counts of place-value units, times 10, 100 or 1,000 (10 where no other is "
                     "named): each count moved to the place that many times as large; written as counts or with "
                     "digits",
            "run": _shift,
            "same": _value,
        },
        "split_power": {
            "words": "10, 100 or 1,000 written as a product of tens: one 10 for each zero",
            "run": lambda b: [10] * _power(b),
        },
        "distribute": {
            "words": "a number written as counts of units, times 10, 100 or 1,000, set up as one multiplication for "
                     "each unit: each unit's count paired with the factor, in any order",
            "run": lambda counts, b: [[{p: n}, b] for p, n in counts.items()],
            "same": lambda v: sorted(_json.dumps(x, sort_keys=True) for x in v),
        },
    },
}

