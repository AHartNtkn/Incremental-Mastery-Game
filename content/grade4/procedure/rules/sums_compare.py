"""Grade 4: sums_compare's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written the way the problems' givens write them: numbers,
or amounts with units, larger unit first ("5 lb 12 oz"). The result is the pair [comparison, difference]: the
comparison "<", "=" or ">" read as the first list's total against the second's, and how much the larger total
exceeds the smaller, as an amount (0 where they are equal).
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


def _size(v):
    s, _ = _amount(v)
    return s


def _total(xs):
    kinds = {_amount(x)[1] for x in xs}
    if len(kinds) > 1:
        raise ValueError("amounts of different kinds")
    return sum((_size(x) for x in xs), _F(0))


def _sign(a, b):
    return "<" if a < b else "=" if a == b else ">"


def _result_check(result, xs, ys):
    if not (isinstance(result, list) and len(result) == 2):
        return False
    a, b = _total(xs), _total(ys)
    sign, diff = result
    if sign != _sign(a, b):
        return False
    if isinstance(diff, (int, float)) and not isinstance(diff, bool) and _units_of(xs + ys):
        size = diff * _SIZE[_KIND[_units_of(xs + ys)[-1]]][_units_of(xs + ys)[-1]]  # a plain number: the smallest unit
    else:
        size = _size(diff)
    return size == abs(a - b)


def _drop_common(xs, ys):
    """Each amount that is in both lists taken out of both, as many times as it is in both."""
    rest = list(ys)
    left = []
    for x in xs:
        match = next((i for i, y in enumerate(rest) if _amount(y) == _amount(x)), None)
        if match is None:
            left.append(x)
        else:
            rest.pop(match)
    return [left, rest]


def _same_lists(v):
    return [sorted(str(_size(x)) for x in part) for part in v]


RULES = {
    "sums_compare": {
        "result": {
            "words": "each list's amounts added, and the totals compared: [\"<\", \"=\" or \">\" for the first total "
                     "against the second, how much the larger total exceeds the smaller]",
            "check": _result_check,
        },
        "drop_common": {
            "words": "the two lists with every amount that is in both taken out of both, as many times as it is in "
                     "both (equal amounts add the same to each total, so the difference stays): [what is left of the "
                     "first list, what is left of the second]",
            "run": _drop_common,
            "same": _same_lists,
        },
    },
}
