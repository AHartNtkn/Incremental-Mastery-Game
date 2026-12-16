"""Grade 4: full_groups_of_total's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Amounts with units are written the way the givens write them ("54 cm");
an amount in two units is [count of the larger unit, count of the smaller unit], the way convert_to_mixed writes it.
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

def _result(xs, size):
    total = [_small(x) for x in xs]
    ch, s = _small(size)
    if not xs or any(c != ch for c, _ in total) or s <= 0:
        raise ValueError((xs, size))
    return int(sum(q for _, q in total) // s)


def _as_product(xs):
    if not xs or any(x != xs[0] for x in xs):
        raise ValueError("not equal amounts")
    return [len(xs), xs[0]]


def _full_groups(amount, size):
    (n, u), = _parts(size)
    if not isinstance(amount, list) or len(amount) != 2 or n.denominator != 1 or n < 1:
        raise ValueError((amount, size))
    whole, rest = amount
    return whole // int(n)


RULES = {
    "full_groups_of_total": {
        "result": {
            "words": "how many complete groups of the given size the amounts make together: their total, in one "
                     "unit, divided by the group size in that unit, leaving out what is left over",
            "run": _result,
        },
        "as_product": {
            "words": "equal amounts to be combined, written as the multiplication that combines them: [how many "
                     "amounts, the amount]",
            "run": _as_product,
        },
        "full_groups": {
            "words": "an amount written in the group size's unit and a smaller unit, the smaller part less than one "
                     "of the larger: how many whole group sizes its larger part holds",
            "run": _full_groups,
        },
    },
}
