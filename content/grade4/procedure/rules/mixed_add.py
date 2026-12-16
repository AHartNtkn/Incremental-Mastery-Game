"""Grade 4: mixed_add's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: a whole number as a
number, a fraction "5/3", a mixed number "13 2/3" (its fraction may be 1 or more before regrouping, "4 4/3"); an
amount may carry its unit after it ("1 7/10 L"). Counts of units, as in "2 ones 1 eighth", are a record keyed by the
unit's value, {"1": 2, "1/8": 1}.
"""
import math as _math
import re as _re
from fractions import Fraction as _F


def _parse(v):
    """(whole part, fractional part as (numerator, denominator) or None, unit or None) of a value as written."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v, None, None
    if not isinstance(v, str):
        raise ValueError(v)
    m = _re.fullmatch(r"(?:(\d[\d,]*)(?: |$))?(?:(\d+)/(\d+))?(?: ?([A-Za-z][A-Za-z ]*))?", v.strip())
    if not m or (m[1] is None and m[2] is None):
        raise ValueError(f"not a whole number, fraction or mixed number: {v!r}")
    w = int(m[1].replace(",", "")) if m[1] else 0
    f = (int(m[2]), int(m[3])) if m[2] else None
    return w, f, m[4]


def _unit(xs):
    units = {_parse(x)[2] for x in xs} - {None}
    if len(units) > 1:
        raise ValueError("amounts in different units")
    return units.pop() if units else None


def _write(w, n, d, unit):
    """w n/d as the problems write it: a whole number alone where n is 0, the fraction alone where w is 0."""
    if n == 0:
        v = w
    elif w == 0:
        v = f"{n}/{d}"
    else:
        v = f"{w} {n}/{d}"
    return v if unit is None else f"{v} {unit}"


def _denominator(xs):
    """The denominator the fractional parts share: the least number each of their denominators divides."""
    ds = [f[1] for _, f, _ in map(_parse, xs) if f]
    return _math.lcm(*ds) if ds else 1


def _parts(xs):
    """The whole parts added and the fractional parts added, over their shared denominator."""
    d = _denominator(xs)
    w = n = 0
    for x in xs:
        xw, f, _ = _parse(x)
        w += xw
        if f:
            n += f[0] * (d // f[1])
    return w, n, d


def _sum(xs):
    w, n, d = _parts(xs)
    return _write(w + n // d, n % d, d, _unit(xs))


def _add(xs):
    if any(isinstance(x, dict) for x in xs):
        out = {}
        for x in xs:
            for k, c in x.items():
                out[k] = out.get(k, 0) + c
        return out
    w, n, d = _parts(xs)
    return _write(w, n, d, _unit(xs))


def _to_units(x):
    w, f, unit = _parse(x)
    if unit is not None or f is None or w == 0:
        raise ValueError("not a mixed number")
    return {"1": w, f"1/{f[1]}": f[0]}


def _from_units(counts):
    merged = {}
    for c in counts:
        for k, n in c.items():
            merged[k] = merged.get(k, 0) + n
    w, n, d = merged.pop("1", 0), 0, 1
    if len(merged) > 1:
        raise ValueError("counts of more than one unit fraction")
    for k, c in merged.items():
        one, d = (int(s) for s in k.split("/"))
        if one != 1:
            raise ValueError(k)
        n = c
    return _write(w, n, d, None)


def _value(v):
    """A form in which equal values written the same way are equal: the value, its unit, and whether its fractional
    part is less than 1 (regrouped)."""
    if isinstance(v, dict):
        return {k: c for k, c in v.items() if c}
    w, f, unit = _parse(v)
    q = w + (_F(*f) if f else 0)
    return [str(q), unit, not f or f[0] < f[1]]


RULES = {
    "mixed_add": {
        "result": {
            "words": "the sum as a mixed number: the whole parts added and the fractional parts added over the "
                     "denominator they share, and fractional parts that make 1 or more regrouped into the whole (a "
                     "whole number where nothing is left over); an amount keeps its unit",
            "run": _sum,
            "same": _value,
        },
        "add": {
            "words": "numbers to add, whole numbers, fractions or mixed numbers: the whole parts added and the "
                     "fractional parts added over the denominator they share, written as one mixed number without "
                     "regrouping; counts of units are added unit by unit",
            "run": _add,
            "same": _value,
        },
        "to_units": {
            "words": "a mixed number written as counts of units: how many ones and how many of its unit fraction",
            "run": _to_units,
        },
        "from_units": {
            "words": "counts of ones and of one unit fraction written as one mixed number: the ones as the whole "
                     "part, the count of the unit fraction as the numerator",
            "run": lambda counts: _from_units(counts),
            "same": _value,
        },
    },
}
