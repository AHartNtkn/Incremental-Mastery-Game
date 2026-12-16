"""Grade 4: gain_losses_missing's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's solutions is in the base or uses another skill
whole, so the skill has no own steps: only its result. Amounts are written the way the givens write them ("6 L 775
mL"); an amount in the smallest unit the givens use may be a plain number, and an amount in two units may be [count
of the larger unit, count of the smaller unit], the way convert_to_mixed writes it.
"""
import re as _re
from fractions import Fraction as _F

def _num(v):
    """An exact number from a value written the way the givens write numbers: a whole number, "1,769", "3/4",
    "3 1/2" or "1.64"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    if not isinstance(v, str):
        raise ValueError(v)
    s = v.strip().replace(",", "")
    m = _re.fullmatch(r"(\d+) (\d+)/(\d+)", s)
    if m:
        return int(m[1]) + _F(int(m[2]), int(m[3]))
    if _re.fullmatch(r"\d+/\d+|\d+(\.\d+)?|\.\d+", s):
        return _F(s)
    raise ValueError(v)


def _out(q):
    """An exact number as a whole number where it is one, else as a fraction "a/b"."""
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"

# Each unit's size in the smallest unit of its chain; a chain lists the units of one kind and system from smallest
# to largest, so the next larger unit of one is the next in its chain. Plural and long spellings name the same unit.
_CHAINS = [
    {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
    {"mm": 1, "cm": 10, "m": 1000, "km": 1000000},
    {"in": 1, "ft": 12, "yd": 36, "mi": 63360},
    {"g": 1, "kg": 1000},
    {"oz": 1, "lb": 16},
    {"mL": 1, "L": 1000},
    {"fl oz": 1, "c": 8, "pt": 16, "qt": 32, "gal": 128},
]
_SPELLINGS = {"sec": "s", "second": "s", "seconds": "s", "minute": "min", "minutes": "min", "mins": "min",
              "hr": "h", "hrs": "h", "hour": "h", "hours": "h", "days": "day", "weeks": "week",
              "inch": "in", "inches": "in", "foot": "ft", "feet": "ft", "yard": "yd", "yards": "yd",
              "mile": "mi", "miles": "mi", "pound": "lb", "pounds": "lb", "lbs": "lb", "ounce": "oz",
              "ounces": "oz", "cup": "c", "cups": "c", "pint": "pt", "pints": "pt", "quart": "qt",
              "quarts": "qt", "gallon": "gal", "gallons": "gal", "l": "L", "ml": "mL"}


def _unit(name):
    """(chain, unit) of a unit name."""
    u = _SPELLINGS.get(name.strip(), name.strip())
    for i, c in enumerate(_CHAINS):
        if u in c:
            return i, u
    raise ValueError(f"unknown unit {name!r}")


def _parts(a):
    """An amount written with units, such as "6 L 775 mL" or "54 cm", as [(count, unit)], in the order written."""
    if not isinstance(a, str):
        raise ValueError(a)
    toks, out, i = a.split(), [], 0
    while i < len(toks):
        n, i = toks[i], i + 1
        if i < len(toks) and _re.fullmatch(r"\d+/\d+", toks[i]) and _re.fullmatch(r"[\d,]+", n):
            n, i = f"{n} {toks[i]}", i + 1
        j = i
        while j < len(toks) and not _re.match(r"[\d.]", toks[j]):
            j += 1
        if j == i:
            raise ValueError(a)
        out.append((_num(n), " ".join(toks[i:j])))
        i = j
    return out


def _small(a):
    """(chain, size of the amount in the smallest unit of its chain)."""
    ps = _parts(a)
    chains = {_unit(u)[0] for _, u in ps}
    if len(chains) != 1:
        raise ValueError(a)
    ch = chains.pop()
    return ch, sum(n * _CHAINS[ch][_unit(u)[1]] for n, u in ps)


def _ratio(larger, smaller):
    """How many of the smaller unit make one of the larger (a whole number), both of one chain."""
    (c1, u1), (c2, u2) = _unit(larger), _unit(smaller)
    r = _F(_CHAINS[c1][u1], _CHAINS[c2][u2])
    if c1 != c2 or r.denominator != 1 or r <= 1:
        raise ValueError((larger, smaller))
    return int(r)


def _next(unit):
    """The next larger unit of a unit's chain."""
    c, u = _unit(unit)
    names = list(_CHAINS[c])
    i = names.index(u)
    if i + 1 == len(names):
        raise ValueError(unit)
    return names[i + 1]


def _write(n, unit):
    """n of a unit written the way the givens write amounts: "1,442 oz"."""
    n = _F(n)
    if n.denominator != 1:
        raise ValueError(n)
    return f"{int(n):,} {unit}"

def _units_of(*amounts):
    """(chain, largest unit, smallest unit) the amounts are written in."""
    us = [_unit(u) for a in amounts for _, u in _parts(a)]
    if len({c for c, _ in us}) != 1:
        raise ValueError(amounts)
    ch = us[0][0]
    sizes = sorted({u for _, u in us}, key=lambda u: _CHAINS[ch][u])
    return ch, sizes[-1], sizes[0]


def _check(result, start, gain, loss, end):
    ch, big, little = _units_of(start, gain, loss, end)
    want = (_small(start)[1] + _small(gain)[1] - _small(loss)[1] - _small(end)[1]) / _CHAINS[ch][little]
    if want < 0:
        raise ValueError("more lost than there was")
    if isinstance(result, list):
        return (len(result) == 2 and all(isinstance(v, int) and not isinstance(v, bool) for v in result)
                and 0 <= result[1] < _ratio(big, little) and result[0] * _ratio(big, little) + result[1] == want)
    if isinstance(result, str) and not _re.fullmatch(r"[\d,./ ]+", result):
        c, q = _small(result)
        return c == ch and q == want * _CHAINS[ch][little]
    return _num(result) == want


RULES = {
    "gain_losses_missing": {
        "result": {
            "words": "the second amount lost: the start amount, plus the amount gained, less the first amount lost, "
                     "less the end amount, in any of the ways the amount can be written",
            "check": _check,
        },
    },
}
