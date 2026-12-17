"""Grade 4: product's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A whole number is a JSON number; a factor already split into its parts
is the list of its parts ([30, 7]) or a record of the count of each place value ({"10": 2, "1": 3}); an amount with a
unit is a string ("54 cm"). The skill's own step sets up the partial products: it produces the list of pairs of
factors the later steps multiply, [[7, 9], [7, 40], [30, 9], [30, 40]]. How the partial products are then added (all
at the end, or row by row, regrouping into the next place as it goes) is the adding, not another method.
"""
import re as _re
from collections import Counter as _Counter
from itertools import product as _cartesian


def _is_whole(x):
    return isinstance(x, int) and not isinstance(x, bool) and x >= 0


def _parts(x):
    """A factor's parts as it is written: a list of parts, a record of place-value counts, or the number itself."""
    if _is_whole(x):
        return [x]
    if isinstance(x, list) and x and all(_is_whole(p) for p in x):
        return list(x)
    if isinstance(x, dict) and x:
        return [int(u) * n for u, n in x.items()]
    raise ValueError(x)


def _whole(x):
    """A factor as one whole number, however it is written."""
    return sum(_parts(x))


def _place_parts(n):
    """A whole number's nonzero place-value parts: 4309 -> [4000, 300, 9]."""
    s = str(n)
    return [int(d) * 10 ** (len(s) - 1 - i) for i, d in enumerate(s) if d != "0"]


def _ways_to_split(x):
    """The ways a factor may be split one level: into its place-value parts, or into the parts it is written as."""
    ways = []
    written = [p for p in _parts(x) if p]
    if len(written) >= 2:
        ways.append(written)
    parts = _place_parts(_whole(x))
    if len(parts) >= 2:
        ways.append(parts)
    return ways


def _key(pairs):
    """Partial products as a multiset: a pair's order, the list's order and pairs with a zero factor don't matter."""
    return frozenset(_Counter(tuple(sorted(p)) for p in pairs if 0 not in p).items())


def _merge(keys):
    c = _Counter()
    for k in keys:
        c.update(dict(k))
    return frozenset(c.items())


def _expansions(x, y, memo):
    """Every set of partial products x × y can be written as by splitting a factor into parts, then any of the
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


def _split_ok(result, a, b):
    if not isinstance(result, list) or not result or not all(
            isinstance(p, list) and len(p) == 2 and all(_is_whole(f) for f in p) for p in result):
        return False
    got = _key(result)
    if got == _key([[_whole(a), _whole(b)]]):
        return False  # nothing split: not partial products
    return got in _expansions(a, b, {})


_AMOUNT = _re.compile(r"^\s*(\d[\d,]*)\s+(\S.*?)\s*$")


def _times(a, b):
    """a × b; where one factor is an amount with a unit ("54 cm"), the product is an amount in that unit."""
    unit = None
    nums = []
    for f in (a, b):
        if isinstance(f, str):
            m = _AMOUNT.match(f)
            if not m or unit is not None:
                raise ValueError(f)
            nums.append(int(m.group(1).replace(",", "")))
            unit = m.group(2)
        else:
            nums.append(_whole(f))
    p = nums[0] * nums[1]
    return p if unit is None else f"{p} {unit}"


RULES = {
    "product": {
        "result": {
            "words": "a times b: each place-value part of one factor times each place-value part of the other (or "
                     "times the other factor whole), the partial products added (where one factor is an amount with "
                     "a unit, the product is in that unit)",
            "run": lambda a, b: _times(a, b),
        },
        "split": {
            "words": "the partial products to work out, as a list of pairs of factors: one factor split into its "
                     "place-value parts (or into the parts it is already written as), each part paired with the other "
                     "factor, and any of those pairs split again the same way; the order of the pairs and of the two "
                     "factors in a pair doesn't matter, and a pair with a zero part may be left out",
            "check": _split_ok,
        },
    },
}
