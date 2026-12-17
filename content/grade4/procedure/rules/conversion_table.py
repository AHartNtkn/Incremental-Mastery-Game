"""Grade 4: conversion_table's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A unit is named as the problems write it ("min", "qt"); an amount in the
smaller unit is a string, a number and the unit ("120 s"); the rule is written "× r", r how many of the smaller unit
make one of the larger, or as r alone; a row may also be the number alone, the unit left off. The table is its rule,
then the amount in the smaller unit for each given count, in the order given.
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


def _ratio(big, small):
    (kb, b), (ks, s) = _UNITS[big], _UNITS[small]
    if kb != ks or b <= s:
        raise ValueError((big, small))
    return _num(_F(b) / s)


def _rule(v):
    """The rule, written "× r" or as r alone, as the number it multiplies by."""
    return _k(str(v).replace("×", "").strip())


def _row(v):
    """An amount in the smaller unit as its number, the unit left off (the table's column says it)."""
    return _k(v if not isinstance(v, str) else v.split()[0])


RULES = {
    "conversion_table": {
        "result": {
            "words": "the rule, multiply by how many of the smaller unit make one of the larger, and then each given "
                     "count of the larger unit times that, in the smaller unit, in the order given",
            "run": lambda big, small, counts: [f"× {_ratio(big, small)}"]
                                              + [f"{_num(n * _q(_ratio(big, small)))} {small}" for n in counts],
            "same": lambda v: [_rule(v[0])] + [_row(x) for x in v[1:]],
        },
        "rule": {
            "words": "the rule that turns a count of the larger unit into the smaller: multiply by how many of the "
                     "smaller unit make one of the larger",
            "run": lambda ratio: f"× {ratio}",
            "same": _rule,
        },
    },
}
