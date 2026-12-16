"""Grade 4: dec_equal_test's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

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


def _units(x):
    """A decimal as a count of ones (its whole part) and a count of its last place (the digits after the point)."""
    q, _, _ = _split(x)
    s = x.strip()
    if "." not in s:
        raise ValueError(x)
    places = len(s.split(".")[1])
    unit = {1: "0.1", 2: "0.01"}[places]
    whole = int(q)
    return _nonzero({"1": whole, unit: int((q - whole) * 10 ** places)})


RULES = {
    "dec_equal_test": {
        "result": {
            "words": "true if the two are the same number, false if not",
            "run": lambda x, y: _val(x) == _val(y),
        },
        "units": {
            "words": "the decimal as counts of place-value units: its whole part as a count of ones and the digits "
                     "after the point as one count of its last place (tenths or hundredths); for two decimals, each of "
                     "them so, in the same order",
            "run": lambda x, y=None: _units(x) if y is None else [_units(x), _units(y)],
            "same": lambda v: [_nonzero(r) for r in v] if isinstance(v, list) else _nonzero(v),
        },
        "regroup": {
            "words": "the same amount with every ten of a unit traded for one of the next larger unit, so that no "
                     "count is ten or more",
            "run": lambda counts: _nonzero(_digits(_record_value(counts))),
            "same": _nonzero,
        },
        "equal": {
            "words": "true if the two amounts (each a number, or counts of place-value units) are the same number, "
                     "false if not",
            "run": lambda x, y: _amount(x) == _amount(y),
        },
    },
}
