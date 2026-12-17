"""Grade 4: product_partial's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A whole number is a JSON number; a factor already split into parts is
the list of its parts ([30, 7]); counts of place-value units are a record keyed by each unit's value ({"100": 15}).
The skill's split step produces the partial products to work out, as a list of pairs of factors:
[[7, 4], [7, 60], [80, 4], [80, 60]].
"""
from collections import Counter as _Counter
from itertools import product as _cartesian


def _is_whole(x):
    return isinstance(x, int) and not isinstance(x, bool) and x >= 0


def _whole(x):
    """A factor as one whole number, whether written as a number or as the list of its parts."""
    if _is_whole(x):
        return x
    if isinstance(x, list) and x and all(_is_whole(p) for p in x):
        return sum(x)
    raise ValueError(x)


def _place_parts(n):
    """A whole number's nonzero place-value parts: 4309 -> [4000, 300, 9]."""
    s = str(n)
    return [int(d) * 10 ** (len(s) - 1 - i) for i, d in enumerate(s) if d != "0"]


def _ways_to_split(x):
    """The ways a factor may be split one level: into its place-value parts, or into the parts it is written as."""
    ways = []
    if isinstance(x, list) and len([p for p in x if p]) >= 2:
        ways.append([p for p in x if p])
    parts = _place_parts(_whole(x))
    if len(parts) >= 2:
        ways.append(parts)
    return ways


def _key(pairs):
    """Partial products as a multiset: a pair's order, the list's order and pairs with a zero factor don't matter."""
    return frozenset(_Counter(tuple(sorted(p)) for p in pairs if 0 not in p).items())


def _expansions(x, y, memo):
    """Every set of partial products that x × y can be written as by splitting a factor into parts, then any of the
    products this gives in the same way, as often as wanted (keeping x × y whole included)."""
    k = (repr(x), repr(y))
    if k in memo:
        return memo[k]
    out = {_key([[_whole(x), _whole(y)]])}
    for parts in _ways_to_split(x):
        for combo in _cartesian(*[_expansions(p, y, memo) for p in parts]):
            out.add(_merge(combo))
    for parts in _ways_to_split(y):
        for combo in _cartesian(*[_expansions(x, q, memo) for q in parts]):
            out.add(_merge(combo))
    memo[k] = out
    return out


def _merge(keys):
    c = _Counter()
    for k in keys:
        c.update(dict(k))
    return frozenset(c.items())


def _split_ok(result, a, b):
    if not isinstance(result, list) or not result or not all(
            isinstance(p, list) and len(p) == 2 and all(_is_whole(f) for f in p) for p in result):
        return False
    got = _key(result)
    if got == _key([[_whole(a), _whole(b)]]):
        return False  # nothing split: not partial products
    return got in _expansions(a, b, {})


def _counts_value(counts):
    if not isinstance(counts, dict) or not counts:
        raise ValueError(counts)
    return sum(int(u) * c for u, c in counts.items())


RULES = {
    "product_partial": {
        "result": {
            "words": "a times b: each place-value part of one factor times each place-value part of the other, the "
                     "partial products added",
            "run": lambda a, b: _whole(a) * _whole(b),
        },
        "split": {
            "words": "the partial products to work out, as a list of pairs of factors: one factor split into its "
                     "place-value parts (or into the parts it is already written as), each part paired with the other "
                     "factor, and any of those pairs split again the same way; the order of the pairs and of the two "
                     "factors in a pair doesn't matter, and a pair with a zero part may be left out",
            "check": _split_ok,
        },
        "compose": {
            "words": "the number a count of place-value units makes: each count times its unit's value, added",
            "run": _counts_value,
        },
    },
}


# ---- what the skill takes (its definition's takes), for picking among the methods of its question (procedure/rules.py)
from fractions import Fraction as _TF


def _tk_parts(v):
    """(whole, numerator, denominator) of a whole number, "a/b" or "w a/b"; numerator and denominator None for a
    whole number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v, None, None
    p = str(v).strip().split()
    w = int(p[0]) if len(p) == 2 else 0
    f = p[-1]
    if "/" not in f:
        return int(f), None, None
    n, d = f.split("/")
    return w, int(n), int(d)


def _tk_val(v):
    w, n, d = _tk_parts(v)
    return _TF(w) + (_TF(n, d) if d else 0)


def _tk_is_fraction(v):
    w, n, d = _tk_parts(v)
    return d is not None and len(str(v).split()) == 1


def _tk_single_digit_times_power_of_ten(n):
    t = str(n)
    return t[0] != "0" and set(t[1:]) <= {"0"}

RULES["product_partial"]["result"]["takes"] = lambda a, b: max(a, b) >= 10 and not _tk_single_digit_times_power_of_ten(a) and not _tk_single_digit_times_power_of_ten(b)
