"""Grade 4: make_with_units's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The amount and the unit amounts are whole numbers, as the problems'
givens write them. A way to make the amount is either a record from each unit used to how many of it ({"120": 1,
"60": 2}) or the list of the unit amounts added, one for each time it is used ([120, 60, 60]); every way is a list
of records.
"""

def _counts(v):
    """A way written either way, as a record from each unit used to how many of it."""
    if isinstance(v, dict):
        out = {}
        for k, c in v.items():
            if not isinstance(c, int) or c < 0:
                raise ValueError("not a count")
            if c:
                out[int(k)] = c
        return out
    if isinstance(v, list) and all(isinstance(u, int) and not isinstance(u, bool) for u in v):
        out = {}
        for u in v:
            out[u] = out.get(u, 0) + 1
        return out
    raise ValueError("not a way to make the amount")


def _makes(v, x, units):
    c = _counts(v)
    return bool(c) and all(u in units for u in c) and sum(u * n for u, n in c.items()) == x


def _every(x, units):
    us = sorted(set(units))
    ways = []

    def go(i, left, so_far):
        if left == 0:
            ways.append(dict(so_far))
            return
        if i == len(us):
            return
        for n in range(left // us[i], -1, -1):
            if n:
                so_far[us[i]] = n
            go(i + 1, left - n * us[i], so_far)
            so_far.pop(us[i], None)
    go(0, x, {})
    return ways


def _result(result, x, units):
    if isinstance(result, list) and result and all(isinstance(w, dict) for w in result):
        got = sorted(sorted(_counts(w).items()) for w in result)
        return got == sorted(sorted(w.items()) for w in _every(x, units)) and len(set(map(str, got))) == len(got)
    return _makes(result, x, units)


def _addends(counts):
    out = []
    for u, n in sorted(_counts(counts).items(), reverse=True):
        out += [u] * n
    return out


RULES = {
    "make_with_units": {
        "result": {
            "words": "how many of each unit amount, added together, make the amount exactly (any one such way; where "
                     "every way is asked for, each different set of counts once)",
            "check": _result,
        },
        "combine": {
            "words": "a number of each unit amount, the units used drawn from those given, whose total is exactly "
                     "the amount",
            "check": lambda result, x, units: isinstance(result, dict) and _makes(result, x, units),
        },
        "addends": {
            "words": "how many of each unit amount are used, written as a sum: each unit amount, once for each time "
                     "it is used, the addends whose total is the amount",
            "run": _addends,
            "same": lambda v: sorted(v),
        },
    },
}
