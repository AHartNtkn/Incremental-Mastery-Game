"""Grade 4: dec_expanded's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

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


_FRACTION_UNIT = {"0.1": "1/10", "0.01": "1/100"}


def _number(x=None, counts=None):
    if (x is None) == (counts is None):
        raise ValueError("one of x and counts")
    return _val(x) if counts is None else _record_value(counts)


def _terms(q, unit_names):
    return [[d, int(p) if _F(p) >= 1 else unit_names[p]] for p, d in _digits(q).items() if d]


def _with_fractions(q):
    return _terms(q, _FRACTION_UNIT)


def _with_decimals(q):
    return _terms(q, {p: p for p in _FRACTION_UNIT})


def _same_terms(v):
    """A sum: its terms in any order."""
    return sorted(v, key=lambda t: str(t))


def _is_form(v):
    return isinstance(v, list) and all(isinstance(t, list) and len(t) == 2 and not isinstance(t[0], list) for t in v)


def _check(result, x=None, counts=None):
    q = _number(x, counts)
    forms = [_same_terms(_with_fractions(q)), _same_terms(_with_decimals(q))]
    if _is_form(result):
        return _same_terms(result) in forms
    return (isinstance(result, list) and len(result) == 2 and all(_is_form(r) for r in result)
            and sorted((_same_terms(r) for r in result), key=str) == sorted(forms, key=str))


RULES = {
    "dec_expanded": {
        "result": {
            "words": "the number in expanded form: a sum with one term for each nonzero digit, each term [digit, "
                     "unit], the digit times its place's unit; units below 1 written as fractions (1/10, 1/100), as "
                     "decimals (0.1, 0.01), or the sum written both ways (a list of the two); terms in any order",
            "check": _check,
        },
        "places": {
            "words": "the digit in each place of the decimal, as counts of place-value units: {unit: digit} from its "
                     "highest place down to its last (a place whose digit is 0 may be left out)",
            "run": lambda x: _digits(_val(x)),
            "same": _nonzero,
        },
        "with_fractions": {
            "words": "the number the counts make, in expanded form: one term [digit, unit] for each nonzero digit, "
                     "units below 1 written as fractions (1/10, 1/100); terms in any order",
            "run": lambda counts: _with_fractions(_record_value(counts)),
            "same": _same_terms,
        },
        "with_decimals": {
            "words": "the number the counts make, in expanded form: one term [digit, unit] for each nonzero digit, "
                     "units below 1 written as decimals (0.1, 0.01); terms in any order",
            "run": lambda counts: _with_decimals(_record_value(counts)),
            "same": _same_terms,
        },
    },
}
