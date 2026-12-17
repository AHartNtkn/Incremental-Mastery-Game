"""Grade 4: sum_vs's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written the way the problems' givens write them: numbers,
fractions "7/12", mixed numbers "3 3/8", amounts with units "2 h 48 min". An amount that a step has written in a
larger and a smaller unit is the pair [count of the larger unit, count of the smaller unit], the way the step that
renames a smaller unit as a larger one writes it; a count of one unit alone, where the problem fixes the unit, is a
plain number. A comparison is "<", "=" or ">", read as the total against the limit.
"""
from fractions import Fraction as _F

# Each unit's size in the smallest unit of its kind.
_SIZE = {
    "length": {"mi": 63360, "yd": 36, "ft": 12, "in": 1},
    "metric length": {"km": 1000000, "m": 1000, "cm": 10, "mm": 1},
    "mass": {"kg": 1000, "g": 1},
    "weight": {"lb": 16, "oz": 1},
    "metric capacity": {"L": 1000, "mL": 1},
    "capacity": {"gal": 16, "qt": 4, "pt": 2, "c": 1},
    "time": {"week": 604800, "day": 86400, "h": 3600, "min": 60, "s": 1},
}
_KIND = {u: k for k, us in _SIZE.items() for u in us}


def _number(v):
    """The exact value of a number as the problems write it: 7, "7", "1,000", "7/8", "8 1/8", "4.50"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if isinstance(v, float):
        return _F(str(v))
    w = str(v).replace(",", "").split()
    if len(w) == 1:
        return _F(w[0])
    if len(w) == 2 and "/" in w[1] and "/" not in w[0]:
        return _F(w[0]) + _F(w[1])
    raise ValueError(v)


def _parts(v):
    """An amount with units, "2 h 48 min", as [(2, "h"), (48, "min")], every unit of one kind."""
    w = str(v).split()
    if not w or len(w) % 2 or any(u not in _KIND for u in w[1::2]):
        raise ValueError(v)
    out = [(_number(w[i]), w[i + 1]) for i in range(0, len(w), 2)]
    if len({_KIND[u] for _, u in out}) != 1:
        raise ValueError(v)
    return out


def _amount(v):
    """(size, kind): a number is (its value, None); an amount with units is (its size in the smallest unit of its
    kind, the kind)."""
    try:
        return _number(v), None
    except (ValueError, ZeroDivisionError):
        ps = _parts(v)
        return sum((n * _SIZE[_KIND[u]][u] for n, u in ps), _F(0)), _KIND[ps[0][1]]


def _units_of(vs):
    """The units the amounts are written in, larger first."""
    us = set()
    for v in vs:
        try:
            us |= {u for _, u in _parts(v)}
        except ValueError:
            pass
    return sorted(us, key=lambda u: _SIZE[_KIND[u]][u], reverse=True)


def _total(xs):
    """The amounts added, as (size, kind); a list among them is a group of amounts that together make one."""
    size, kinds = _F(0), set()
    for x in xs:
        s, k = _total(x) if isinstance(x, list) else _amount(x)
        size += s
        kinds.add(k)
    if len(kinds) > 1:
        raise ValueError("amounts of different kinds")
    return size, (kinds.pop() if kinds else None)


def _sign(a, b):
    return "<" if a < b else "=" if a == b else ">"


def _counts(v):
    """An amount as its list of counts, larger unit first: a pair [larger, smaller] as it is, a number alone, an
    amount with units as the count of each unit it is written in."""
    if isinstance(v, list):
        return [_number(c) for c in v]
    try:
        return [_number(v)]
    except (ValueError, ZeroDivisionError):
        return [n for n, _ in _parts(v)]


def _compare(total, limit):
    """"<", "=" or ">": the total against the limit. Two amounts written alike (numbers, or amounts with units) are
    compared by size; where either is written as counts [larger, smaller], the counts are compared larger unit
    first, the other read as its counts larger unit first."""
    if not isinstance(total, list) and not isinstance(limit, list):
        (a, ka), (b, kb) = _amount(total), _amount(limit)
        if ka != kb:
            raise ValueError("amounts of different kinds")
        return _sign(a, b)
    a, b = _counts(total), _counts(limit)
    n = max(len(a), len(b))
    a, b = a + [_F(0)] * (n - len(a)), b + [_F(0)] * (n - len(b))
    return _sign(a, b)


def _result(xs, limit):
    (t, kt), (l, kl) = _total(xs), _amount(limit)
    if kt != kl:
        raise ValueError("amounts of different kinds")
    return _sign(t, l)


def _add(xs):
    """Amounts written as [larger, smaller] counts (a plain number: a count of the larger unit alone), added unit
    by unit."""
    big = small = 0
    for x in xs:
        if isinstance(x, list):
            if len(x) != 2:
                raise ValueError(x)
            big, small = big + x[0], small + x[1]
        else:
            big += x
    return [big, small]


def _top_up(larger, left):
    """[larger + 1, left]: whole larger units, the one more that an amount topped up to a whole larger unit makes,
    and what is left of the smaller unit."""
    for v in (larger, left):
        if isinstance(v, bool) or not isinstance(v, int) or v < 0:
            raise ValueError(v)
    return [larger + 1, left]


RULES = {
    "sum_vs": {
        "result": {
            "words": "the amounts added, and their total compared with the limit: \"<\" if the total is below it, "
                     "\"=\" if at it, \">\" if above it",
            "run": _result,
        },
        "add": {
            "words": "amounts written as counts of a larger and a smaller unit, [larger, smaller] (a plain number "
                     "counting the larger unit alone), added unit by unit: [the larger counts added, the smaller "
                     "counts added]",
            "run": _add,
        },
        "total": {
            "words": "the total of the amounts, where one amount's smaller part has been topped up to a whole larger "
                     "unit by borrowing from another's smaller part: [the count of whole larger units plus the one the "
                     "top-up makes, what is left of the smaller unit after the borrowing]",
            "run": lambda larger, left: _top_up(larger, left),
        },
        "compare": {
            "words": "the total against the limit: \"<\", \"=\" or \">\"; amounts written as counts of a larger "
                     "and a smaller unit are compared by the larger counts first, and by the smaller counts where "
                     "the larger are equal",
            "run": _compare,
        },
    },
}
