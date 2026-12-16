"""Grade 4: mixed_difference's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount is written the way the problems' givens write it: counts
with their units, larger unit first ("7 yd 1 ft", "4,215 mL", "10 km"). A count of one unit alone, where the step
or the skill fixes the unit, is a plain number. A count-up step's result is the pair [jump, where it lands].

The skill's givens are a and b, and unit: "mixed" where the answer is wanted in two units, otherwise any equal
amount counts. Its result may be written as one amount, as a list of amounts that together make it, or, as the
solutions that subtract unit by unit write it, as the list of counts of the units a and b are written in, larger
first; a plain number alone is a count of the smallest of those units.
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


def _count(s):
    if isinstance(s, bool):
        raise ValueError(s)
    if isinstance(s, int):
        return _F(s)
    return _F(str(s).replace(",", ""))


def _parts(v):
    """An amount written "7 yd 1 ft" as [(7, "yd"), (1, "ft")]; every unit of one kind."""
    if not isinstance(v, str):
        raise ValueError(v)
    w = v.split()
    if not w or len(w) % 2:
        raise ValueError(v)
    out = [(_count(w[i]), w[i + 1]) for i in range(0, len(w), 2)]
    if len({_KIND[u] for _, u in out}) != 1:
        raise ValueError(v)
    return out


def _kind(v):
    return _KIND[_parts(v)[0][1]]


def _size(u):
    return _SIZE[_KIND[u]][u]


def _value(v):
    """An amount, or a list of amounts that together make one, in the smallest unit of its kind."""
    if isinstance(v, list):
        return sum((_value(x) for x in v), _F(0))
    return sum((n * _size(u) for n, u in _parts(v)), _F(0))


def _units(*vs):
    """The units the amounts are written in, larger first."""
    us = {u for v in vs for _, u in _parts(v)}
    return sorted(us, key=_size, reverse=True)


def _write(counts):
    """{unit: count} written larger first, counts of 0 left out (all 0: the smallest unit's 0)."""
    us = sorted(counts, key=_size, reverse=True)
    out = [f"{_num(counts[u])} {u}" for u in us if counts[u]]
    return " ".join(out) if out else f"0 {us[-1]}"


def _num(q):
    q = _F(q)
    if q.denominator != 1:
        raise ValueError(q)
    return f"{int(q):,}"


def _by_unit(v):
    out = {}
    for n, u in _parts(v):
        out[u] = out.get(u, 0) + n
    return out


def _same_amount(v):
    """Amounts equal in size are the same result."""
    return str(_value(v))


def _same_pair(v):
    return [str(_value(x)) for x in v]


def _same_counts(v):
    """The count of each unit, as written, units of count 0 left out."""
    return sorted((u, str(n)) for u, n in _by_unit(v).items() if n)


# result

def _answer_value(result, a, b):
    if isinstance(result, bool):
        raise ValueError(result)
    us = _units(a, b)
    if isinstance(result, int):
        return result * _size(us[-1])
    if isinstance(result, list) and result and all(isinstance(x, int) and not isinstance(x, bool) for x in result):
        if len(result) != len(us):
            raise ValueError(result)
        return sum(n * _size(u) for n, u in zip(result, us))
    return _value(result)


def _result(result, a, b, unit=None):
    x, y = _value(a), _value(b)
    want = abs(x - y)
    if _answer_value(result, a, b) != want:
        return False
    if unit != "mixed":
        return True
    big, small = _units(a, b)[0], _units(a, b)[-1]
    n, r = divmod(want, _size(big))
    if isinstance(result, list) and all(isinstance(c, int) for c in result):
        return len(result) == 2 and result == [n, r // _size(small)]
    counts = {} if isinstance(result, list) else _by_unit(result)
    if isinstance(result, list):
        for t in result:
            for u, c in _by_unit(t).items():
                counts[u] = counts.get(u, 0) + c
    counts = {u: c for u, c in counts.items() if c}
    return set(counts) <= {big, small} and counts.get(big, 0) == n and counts.get(small, 0) * _size(small) == r


# own steps

def _rename(result, amount):
    """One of the amount's larger unit taken out and written in a smaller unit (or set beside the rest)."""
    total = _value(amount)
    if _value(result) != total:
        return False
    kind = _kind(amount)
    smallest = _units(amount)[-1]
    larger = [u for u in _SIZE[kind] if _size(u) > _size(smallest)] or [smallest]
    if isinstance(result, str):
        us = _units(result)
        if len(us) != 2:
            return False
        big = us[0]
        return _by_unit(result)[big] == total // _size(big) - 1
    if not (isinstance(result, list) and len(result) == 2):
        return False
    big = _units(amount)[0]
    if big in larger and any(_value(t) == _size(big) for t in result):
        return True  # the amount less one larger unit, and that one larger unit beside it
    for u in larger:  # the remaining larger units, and the rest in the smaller unit
        if _value(result[0]) == (total // _size(u) - 1) * _size(u) and total // _size(u) >= 1:
            return True
    return False


def _subtract(x, y):
    """x − y, each unit's count of y taken from x's count of that unit."""
    cx, cy = _by_unit(x), _by_unit(y)
    out = dict(cx)
    for u, n in cy.items():
        if out.get(u, 0) < n:
            raise ValueError(f"{x} has fewer {u} than {y}")
        out[u] = out.get(u, 0) - n
    return _write(out)


def _larger_first(x, y):
    """x less y's larger units, and y's smaller units still to take away."""
    us = _units(y)
    big, rest = us[0], [f"{_num(n)} {u}" for n, u in _parts(y) if u != us[0]]
    taken = _subtract(x, f"{_num(_by_unit(y)[big])} {big}")
    if len(rest) != 1:
        raise ValueError(y)
    return [taken, rest[0]]


def _to_next(result, start):
    """[jump, landing]: the landing the next whole number of a larger unit above start, the jump what takes start
    there."""
    if not (isinstance(result, list) and len(result) == 2):
        return False
    jump, land = _value(result[0]), _value(result[1])
    s = _value(start)
    if jump <= 0 or s + jump != land:
        return False
    smallest = _units(start)[-1]
    for u in _SIZE[_kind(start)]:
        if _size(u) > _size(smallest) and land == (s // _size(u) + 1) * _size(u):
            return True
    return False


def _jump(result, start, target):
    """[jump, landing]: from start up to the target; or up to the target's count of the larger unit, the smaller
    count kept; or, from a whole number of the larger unit, up by the target's smaller count."""
    if not (isinstance(result, list) and len(result) == 2):
        return False
    jump, land = _value(result[0]), _value(result[1])
    s, t = _value(start), _value(target)
    if jump <= 0 or s + jump != land:
        return False
    if land == t:
        return True
    big = _units(target)[0]
    smaller = sum((n * _size(u) for n, u in _parts(target) if u != big), _F(0))
    if land > t:
        return False
    if land == s + (t - smaller) - (s // _size(big)) * _size(big) and land % _size(big) == s % _size(big):
        return True  # the larger count raised to the target's
    return s % _size(big) == 0 and land == s + smaller


def _add(xs):
    """The amounts added, written in the units they use, each unit's count below one of the next larger used."""
    total = _value(xs)
    us = _units(*xs)
    out = {}
    for u in us:
        out[u], total = divmod(total, _size(u))
    return _write(out)


def _regroup(result, amount):
    """The amount, in one unit, written in a larger unit and that unit, the smaller count below one larger."""
    if not isinstance(result, str) or _value(result) != _value(amount):
        return False
    small = _units(amount)[-1]
    us = _units(result)
    if us[-1] != small or len(us) > 2 or _size(us[0]) <= _size(small):
        return False
    return _by_unit(result).get(small, 0) * _size(small) < _size(us[0])


def _split(amount, part):
    """[part, the rest]: the amount split into the part and what is left."""
    rest = _subtract(amount, part)
    return [part, rest]


RULES = {
    "mixed_difference": {
        "result": {
            "words": "how much the larger of a and b exceeds the smaller, as an amount; where unit is \"mixed\", "
                     "written in the larger and the smaller of the units a and b use, the smaller count below one "
                     "of the larger. Written as one amount, as amounts that together make it, or as the counts of "
                     "the units a and b use (larger first); a plain number alone counts the smallest of them",
            "check": _result,
        },
        "rename": {
            "words": "the amount with one of its larger unit taken out: that one written as the smaller unit and "
                     "joined to the smaller count (or written beside what is left of the larger units), or that "
                     "one larger unit set beside the amount less it",
            "check": _rename,
        },
        "subtract": {
            "words": "x minus y, unit by unit: each count of y taken from x's count of the same unit",
            "run": _subtract,
            "same": _same_counts,
        },
        "larger_first": {
            "words": "x less y's count of the larger unit (unit by unit), and y's smaller count still to take away",
            "run": _larger_first,
            "same": lambda v: [_same_counts(v[0]), _same_amount(v[1])],
        },
        "to_next": {
            "words": "counting up from an amount: the next whole number of a larger unit above it, and the jump "
                     "that takes it there; the pair [jump, landing]",
            "check": _to_next,
        },
        "jump": {
            "words": "counting up from an amount toward a target: the jump that lands on the target, or on the "
                     "target's count of the larger unit with the smaller count kept, or, from a whole number of the "
                     "larger unit, the jump of the target's smaller count; the pair [jump, landing]",
            "check": _jump,
        },
        "add": {
            "words": "amounts added: their total, regrouping the smaller unit into the larger where it makes one",
            "run": _add,
            "same": _same_amount,
        },
        "regroup": {
            "words": "an amount in the smaller unit written in a larger unit and the smaller: as many of the larger "
                     "as fit, and the rest in the smaller",
            "check": _regroup,
        },
        "split": {
            "words": "an amount split into a given part and the rest: [part, amount minus part]",
            "run": _split,
            "same": _same_pair,
        },
    },
}
