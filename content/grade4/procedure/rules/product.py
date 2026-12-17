"""Grade 4: product's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A whole number is a JSON number; a number already split into its
place-value parts is a list of the parts ([30, 7]) or a record of the count of each place value ({"10": 2, "1": 3});
an amount with a unit is a string ("54 cm"). The skill's own step sets up the partial products: it produces the
list of pairs of factors the later steps multiply, [[7, 9], [7, 40], [30, 9], [30, 40]].
"""
import re as _re
from collections import Counter as _Counter


def _whole(x):
    """A factor as one whole number, however it is written."""
    if isinstance(x, bool):
        raise ValueError(x)
    if isinstance(x, int):
        return x
    if isinstance(x, list):
        return sum(_whole(p) for p in x)
    if isinstance(x, dict):
        return sum(int(u) * n for u, n in x.items())
    raise ValueError(x)


def _place_parts(n):
    """A whole number's place-value parts, largest first: 4309 -> [4000, 300, 0, 9]."""
    s = str(n)
    return [int(d) * 10 ** (len(s) - 1 - i) for i, d in enumerate(s)]


def _splits(x):
    """Every way the factor may stand in the partial products: kept whole, or as its place-value parts (or the
    parts it is already written as)."""
    out = [[_whole(x)], _place_parts(_whole(x))]
    if isinstance(x, list):
        out.append([_whole(p) for p in x])
    if isinstance(x, dict):
        out.append([int(u) * n for u, n in x.items()])
    return out


def _pairs_key(pairs):
    """Partial products as a set to compare: each pair's order, the list's order and pairs with a zero factor
    (which add nothing) don't matter."""
    return _Counter(tuple(sorted(p)) for p in pairs if 0 not in p)


def _split_ok(result, a, b):
    if not isinstance(result, list) or not all(isinstance(p, list) and len(p) == 2 and
                                                all(isinstance(f, int) for f in p) for p in result):
        return False
    got = _pairs_key(result)
    for pa in _splits(a):
        for pb in _splits(b):
            if len([p for p in pa if p]) < 2 and len([q for q in pb if q]) < 2:
                continue  # nothing split: not partial products
            if got == _pairs_key([[p, q] for p in pa for q in pb]):
                return True
    return False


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
            "words": "a times b, worked place by place: each place-value part of one factor times each place-value "
                     "part of the other, regrouping ten of a unit as one of the next, the partial products added "
                     "(where one factor is an amount with a unit, the product is in that unit)",
            "run": lambda a, b: _times(a, b),
        },
        "split": {
            "words": "the partial products to work out, as a list of pairs of factors: each place-value part of one "
                     "factor paired with each place-value part of the other (one factor may be kept whole); the "
                     "order of the pairs and of the two factors in a pair doesn't matter, and a pair with a zero "
                     "part may be left out",
            "check": lambda result, a, b: _split_ok(result, a, b),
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

RULES["product"]["result"]["takes"] = lambda a, b: not _tk_single_digit_times_power_of_ten(a) and not _tk_single_digit_times_power_of_ten(b)
