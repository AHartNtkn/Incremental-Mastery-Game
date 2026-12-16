"""Grade 4: sum's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Every step of the skill's method is a step of another skill or of the
base, so the skill has only its result. The addends are given as a and b, or as a list ns. An addend is a whole
number, or is written the way givens are: a fraction "7/12", a mixed number "4 4/10", a decimal "4.50", or an amount
in one unit "420 g". Adding counts of one unit is the same skill whatever the unit, so fractions with one
denominator add as counts of that fraction, and amounts in one unit as counts of that unit.
"""
import re as _re
from fractions import Fraction as _F


def _parse(x):
    """(value, unit) of one addend; unit None for a plain number, fraction, mixed number or decimal."""
    if isinstance(x, bool):
        raise ValueError(x)
    if isinstance(x, int):
        return _F(x), None
    if isinstance(x, float):
        return _F(str(x)), None
    if not isinstance(x, str):
        raise ValueError(x)
    s = x.replace(",", "").strip()
    m = _re.fullmatch(r"(\d+(?:\.\d+)?|\d+ \d+/\d+|\d+/\d+)(?: ([A-Za-z]+))?", s)
    if not m:
        raise ValueError(x)
    num, unit = m.groups()
    if " " in num:
        w, f = num.split(" ")
        return _F(w) + _F(f), unit
    return _F(num), unit


def _den(x):
    m = _re.search(r"/(\d+)", x) if isinstance(x, str) else None
    return int(m.group(1)) if m else None


def _sum(a=None, b=None, ns=None):
    xs = list(ns) if ns is not None else [a, b]
    if ns is not None and (a is not None or b is not None) or len(xs) < 2:
        raise ValueError("not two or more addends")
    parsed = [_parse(x) for x in xs]
    units = {u for _, u in parsed}
    if len(units) != 1:
        raise ValueError("addends in different units")
    unit = units.pop()
    total = sum(v for v, _ in parsed)
    dens = {_den(x) for x in xs if _den(x)}
    if dens:
        if len(dens) != 1:
            raise ValueError("fractions with different denominators")
        d = dens.pop()
        out = f"{total.numerator * (d // total.denominator)}/{d}"
    elif total.denominator == 1:
        out = int(total)
    else:
        places = max(len(str(x).partition(".")[2]) for x in xs)
        out = f"{float(total):.{places}f}"
    return out if unit is None else f"{out} {unit}"


def _same(v):
    value, unit = _parse(v)
    return [str(value), unit]


RULES = {
    "sum": {
        "result": {
            "words": "the addends added: the counts of each place-value unit added, ten of a unit regrouped as one of "
                     "the next (fractions with one denominator: their numerators added over it; amounts in one unit: "
                     "their counts added, in that unit)",
            "run": _sum,
            "same": _same,
        },
    },
}
