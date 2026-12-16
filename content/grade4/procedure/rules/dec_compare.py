"""Grade 4: dec_compare's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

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


def _greater(x, y):
    a, b = _val(x), _val(y)
    return "equal" if a == b else x if a > b else y


def _place_digits(q):
    """{place: digit} of a number with at most hundredths, for every place."""
    n = q * 100
    if n.denominator != 1:
        raise ValueError(q)
    n = int(n)
    return {p: (n // int(_F(p) * 100)) % 10 for p in _PLACES}


def _first_difference(x, y):
    a, b = _place_digits(_val(x)), _place_digits(_val(y))
    for p in _PLACES:
        if a[p] != b[p]:
            return _NAMES[p]
    return "none"


def _hundredths(x):
    return f"{_val(x) * 100}/100"


RULES = {
    "dec_compare": {
        "result": {
            "words": "the greater of the two decimals, or \"equal\" when they are the same number (a decimal and the "
                     "same decimal with zeros at the end are the same number)",
            "run": _greater,
            "same": _same_num,
        },
        "locate": {
            "words": "the point where the number lies on a number line marked in tenths and hundredths, named by the "
                     "decimal at that point",
            "run": lambda x: _dec(_val(x)),
            "same": _same_num,
        },
        "hundredths": {
            "words": "the number written as a count of hundredths, a fraction over 100; for two numbers, each of them "
                     "so, in the same order",
            "run": lambda x, y=None: _hundredths(x) if y is None else [_hundredths(x), _hundredths(y)],
        },
        "place_to_compare": {
            "words": "the largest place (hundreds, tens, ones, tenths, hundredths) in which the two numbers' digits "
                     "differ, the place whose digits decide which is greater; \"none\" if no place differs",
            "run": _first_difference,
        },
        "compare": {
            "words": "the greater of the two numbers, or \"equal\" when they are the same number",
            "run": _greater,
            "same": _same_num,
        },
    },
}
