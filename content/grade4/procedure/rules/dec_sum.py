"""Grade 4: dec_sum's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: whole numbers as
numbers; decimals, fractions and mixed numbers as strings ("4.50", "7/12", "4 4/10"), with a unit after the number
where the problem gives one ("3 kg"); counts of place-value units as a record {unit: count} keyed "100", "10", "1",
"0.1", "0.01"; true/false as booleans.
"""
import re
from fractions import Fraction as _F

_NUM = re.compile(r"^\s*(?P<pre>[^\d\s./]*)\s*(?P<num>\d+\s+\d+/\d+|\d+/\d+|\d+(?:\.\d+)?)\s*(?P<unit>.*?)\s*$")
_PLACES = ["1000", "100", "10", "1", "0.1", "0.01"]
_NAMES = {"1000": "thousands", "100": "hundreds", "10": "tens", "1": "ones", "0.1": "tenths", "0.01": "hundredths"}


def _split(v):
    """(exact value, text before the number, unit after it) of a number written as a whole number, decimal,
    fraction or mixed number, with or without a unit."""
    if isinstance(v, bool) or not isinstance(v, (int, str)):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v), "", ""
    m = _NUM.match(v)
    if not m:
        raise ValueError(v)
    n = m["num"]
    if " " in n:
        w, f = n.split()
        q = int(w) + _F(f)
    else:
        q = _F(n)
    return q, m["pre"], m["unit"]


def _val(v):
    return _split(v)[0]


def _with(q_text, pre, unit):
    return (pre + q_text + (" " + unit if unit else "")).strip()


def _dec(q, places=None):
    """q as a decimal, with the given number of places, or as few as it needs (none for a whole number)."""
    if places is None:
        places = 0 if q.denominator == 1 else 1 if (q * 10).denominator == 1 else 2
    n = q * 10 ** places
    if n.denominator != 1:
        raise ValueError(q)
    n = int(n)
    if places == 0:
        return str(n)
    s = str(n).rjust(places + 1, "0")
    return s[:-places] + "." + s[-places:]


def _mixed(q, den=None):
    """q as a whole number, a fraction less than 1, or a mixed number, over den (default: q's own denominator)."""
    den = den or q.denominator
    n = q * den
    if n.denominator != 1:
        raise ValueError(q)
    w, r = divmod(int(n), den)
    if r == 0:
        return str(w)
    return f"{r}/{den}" if w == 0 else f"{w} {r}/{den}"


def _record_value(rec):
    return sum(_F(k) * c for k, c in rec.items())


def _amount(v):
    """The value of a number, or of counts of place-value units written as a record."""
    return _record_value(v) if isinstance(v, dict) else _val(v)


def _digits(q):
    """{unit: digit} for every place of q from its highest nonzero place down to the ones and on to its last
    nonzero decimal place."""
    out = {}
    rest = q
    started = False
    for p in _PLACES:
        u = _F(p)
        d = int(rest // u)
        rest -= d * u
        if d or started or p == "1" or (u < 1 and rest + d * u > 0):
            started = True
            out[p] = d
        if u < 1 and rest == 0:
            break
    if rest:
        raise ValueError(q)
    return out


def _nonzero(rec):
    return {k: c for k, c in rec.items() if c}


def _same_num(v):
    """A number by its value and unit; anything else as it is."""
    try:
        q, pre, unit = _split(v)
        return ["number", str(q), pre, unit]
    except ValueError:
        return v


def _is_decimal_text(v):
    return isinstance(v, int) and not isinstance(v, bool) or isinstance(v, str) and re.fullmatch(r"\d+(\.\d+)?", v.strip()) is not None


def _same_decimal(v):
    """A number written as a decimal, by its value; anything else as it is."""
    return ["decimal", str(_val(v))] if _is_decimal_text(v) else ["other", v]


def _flat(xs):
    for x in xs:
        if isinstance(x, list):
            yield from _flat(x)
        else:
            yield x


def _dec_or_mixed(q):
    try:
        return _dec(q)
    except ValueError:
        return _mixed(q)


def _total(xs):
    parts = [_split(x) for x in _flat(xs)]
    pre = {p for _, p, _ in parts}
    units = {u for _, _, u in parts}
    if len(pre) > 1 or len(units) > 1:
        raise ValueError("amounts in different units")
    return _with(_dec_or_mixed(sum(q for q, _, _ in parts)), pre.pop(), units.pop())


def _as_fraction(x):
    q, pre, unit = _split(x)
    s = x.strip()[len(pre):].strip()
    places = len(s.split()[0].split(".")[1])
    return _with(_mixed(q, 10 ** places), pre, unit)


RULES = {
    "dec_sum": {
        "result": {
            "words": "the total of the numbers, in their unit if they have one; written as a decimal or as a whole, "
                     "fraction or mixed number, any of these equal to it counts",
            "run": _total,
            "same": _same_num,
        },
        "as_fraction": {
            "words": "the decimal written as a fraction or mixed number with denominator 10 if it has tenths and 100 if "
                     "it has hundredths, not simplified, keeping its unit; for two decimals, each of them so, in the "
                     "same order",
            "run": lambda x, y=None: _as_fraction(x) if y is None else [_as_fraction(x), _as_fraction(y)],
        },
        "to_hundredths": {
            "words": "the decimal written to hundredths: a decimal to tenths with a 0 added in the hundredths place",
            "run": lambda x: _dec(_val(x), 2),
        },
    },
}
