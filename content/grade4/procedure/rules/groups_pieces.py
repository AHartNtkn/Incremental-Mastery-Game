"""Grade 4: groups_pieces's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts with units are written the way the givens write them ("1 h 17
min", "3 min"); a multiplication set up for a later step is [the whole number, the amount].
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

def _result(k, x, s):
    cx, qx = _small(x)
    cs, qs = _small(s)
    if isinstance(k, bool) or not isinstance(k, int) or cx != cs or qs <= 0:
        raise ValueError((k, x, s))
    n = k * qx / qs
    if n.denominator != 1:
        raise ValueError("the pieces don't make the amounts exactly")
    return int(n)


def _distribute(k, x):
    ps = _parts(x)
    if isinstance(k, bool) or not isinstance(k, int) or len(ps) < 2:
        raise ValueError((k, x))
    return [[k, _write(n, u)] for n, u in ps]


def _split(amount):
    (n, u), = _parts(amount)
    r = _ratio(_next(u), u)
    return [_write(n - n % r, u), _write(n % r, u)]


def _join(xs):
    ps = [p for x in xs for p in _parts(x)]
    ch = {_unit(u)[0] for _, u in ps}
    if len(ch) != 1:
        raise ValueError(xs)
    ch = ch.pop()
    units = sorted({_unit(u)[1] for _, u in ps}, key=lambda u: _CHAINS[ch][u])
    big, little = units[-1], units[0]
    total = sum(n * _CHAINS[ch][_unit(u)[1]] for n, u in ps) / _CHAINS[ch][little]
    r = _ratio(big, little) if big != little else 1
    whole, rest = divmod(total, r)
    if big == little or not whole:
        return _write(total, little)
    return _write(whole, big) + (" " + _write(rest, little) if rest else "")


def _per_larger(s):
    (n, u), = _parts(s)
    q = _ratio(_next(u), u) / n
    if q.denominator != 1:
        raise ValueError("the pieces don't fill one larger unit exactly")
    return int(q)


RULES = {
    "groups_pieces": {
        "result": {
            "words": "how many pieces of size s make k amounts of x together: k times x, divided by s, both in one "
                     "unit",
            "run": _result,
        },
        "distribute": {
            "words": "k times an amount written in two units, set up as one multiplication for each part: [[k, the "
                     "larger part], [k, the smaller part]]",
            "run": _distribute,
        },
        "split": {
            "words": "an amount of one unit split into [the most whole ones of the next larger unit it holds, still "
                     "written in its own unit; what is left, less than one of the larger unit]",
            "run": _split,
        },
        "join": {
            "words": "amounts added and written as a whole number of the largest unit among them and what is left "
                     "in the smallest, less than one of the largest (left out when nothing is left)",
            "run": _join,
        },
        "per_larger": {
            "words": "how many pieces of size s make one of the next larger unit than s's unit: that unit in s's "
                     "unit, divided by s",
            "run": _per_larger,
        },
    },
}
