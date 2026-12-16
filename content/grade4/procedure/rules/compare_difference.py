"""Grade 4: compare_difference's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are whole numbers, or strings as written: a number (whole,
decimal, fraction or mixed) and its unit, maybe in several units ("1 m 47 cm"). Two amounts are the same when they
are the same size, in whatever units they are written.
"""
from fractions import Fraction as _F


def _q(v):
    """A number as written (a whole number, "29.2", "7/12", "4 4/10", "40,203") as an exact fraction."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, (int, float)):
        return _F(v)
    parts = str(v).replace(",", "").split()
    if len(parts) == 2:
        return _F(parts[0]) + _F(parts[1])
    if len(parts) != 1:
        raise ValueError(v)
    return _F(parts[0])


def _num(q):
    """An exact number as a whole number where it is one, otherwise as a fraction or mixed number."""
    q = _F(q)
    if q.denominator == 1:
        return int(q)
    w, r = divmod(q.numerator, q.denominator)
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _k(v):
    """A number in a form that two equal numbers share, however each is written."""
    return str(_q(v))


# how many of each kind's smallest listed unit make one of the unit
_UNITS = {
    "km": ("metric length", 100000), "m": ("metric length", 100), "cm": ("metric length", 1),
    "mm": ("metric length", _F(1, 10)),
    "mi": ("length", 63360), "yd": ("length", 36), "ft": ("length", 12), "in": ("length", 1),
    "kg": ("metric mass", 1000), "g": ("metric mass", 1),
    "lb": ("mass", 16), "oz": ("mass", 1),
    "L": ("metric capacity", 1000), "mL": ("metric capacity", 1),
    "gal": ("capacity", 16), "qt": ("capacity", 4), "pt": ("capacity", 2), "c": ("capacity", 1),
    "day": ("time", 86400), "h": ("time", 3600), "min": ("time", 60), "s": ("time", 1),
}


def _amount(v):
    """An amount as (kind, size in the kind's smallest unit); a bare number as (None, the number). An amount may be
    written in several units ("1 m 47 cm"), each with a whole, decimal, fraction or mixed number."""
    if not isinstance(v, str):
        return None, _q(v)
    kind, total, nums = None, _F(0), []
    for tok in v.replace(",", "").split():
        if tok in _UNITS:
            k, size = _UNITS[tok]
            if not nums or (kind and k != kind):
                raise ValueError(v)
            kind, total, nums = k, total + _q(" ".join(nums)) * size, []
        else:
            nums.append(tok)
    if nums:
        if kind:
            raise ValueError(v)
        return None, _q(" ".join(nums))
    return kind, total


def _unit_of(v):
    """The last (smallest) unit an amount is written in, or None for a bare number."""
    toks = [t for t in str(v).split() if t in _UNITS] if isinstance(v, str) else []
    return toks[-1] if toks else None


def _write(kind_size, unit):
    """(kind, size) written in one unit."""
    kind, size = kind_size
    if kind is None:
        return _num(size)
    n = _num(size / _UNITS[unit][1])
    return f"{n} {unit}"


def _size(v):
    kind, size = _amount(v)
    return [kind, str(size)]


def _difference(a, b):
    (ka, sa), (kb, sb) = _amount(a), _amount(b)
    if ka != kb:
        raise ValueError((a, b))
    units = [u for u in (_unit_of(a), _unit_of(b)) if u]
    unit = min(units, key=lambda u: _UNITS[u][1]) if units else None
    return _write((ka, abs(sa - sb)), unit)


def _as_fraction(a):
    """A decimal amount with its number written as a fraction over 10, 100, ... (as many zeros as decimal places)."""
    num, *unit = a.split()
    whole, _, places = num.replace(",", "").partition(".")
    if not places:
        raise ValueError(a)
    frac = f"{int(whole + places)}/{10 ** len(places)}"
    return " ".join([frac, *unit])


def _as_hundredths(a):
    """An amount whose number is a fraction, rewritten with denominator 100."""
    num, *unit = a.split()
    n, d = (int(x) for x in num.split("/"))
    if 100 % d:
        raise ValueError(a)
    return " ".join([f"{n * (100 // d)}/100", *unit])


def _one_unit(v):
    """The one unit an amount is written in, or None for a bare number or an amount in several units."""
    toks = [t for t in str(v).split() if t in _UNITS] if isinstance(v, str) else []
    return toks[0] if len(toks) == 1 else None


def _result_check(result, a, b):
    """The difference as an amount, or, where a and b are both written in the same one unit, as the plain count of
    that unit (the way the subtraction that finds it records it)."""
    want = _difference(a, b)
    if not isinstance(result, str) and _one_unit(a) and _one_unit(a) == _one_unit(b):
        return _size(result) == _size(want.rsplit(" ", 1)[0])
    return _size(result) == _size(want)


RULES = {
    "compare_difference": {
        "result": {
            "words": "how much the larger amount is more than the smaller: the smaller taken from the larger, in the "
                     "same kind of unit (where both are in one unit, a plain number is a count of that unit)",
            "check": _result_check,
        },
        "as_fraction": {
            "words": "the decimal amount with its number written as a fraction: the digits without the point over "
                     "10 for one decimal place, 100 for two; the unit kept",
            "run": lambda a: _as_fraction(a),
        },
        "as_hundredths": {
            "words": "the amount with its fraction rewritten in hundredths: numerator and denominator multiplied by "
                     "what makes the denominator 100; the unit kept",
            "run": lambda a: _as_hundredths(a),
        },
    },
}
