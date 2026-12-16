"""Grade 4: dec_order's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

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


def _sorted(xs, order):
    if order not in ("ascending", "descending"):
        raise ValueError(order)
    return sorted(xs, key=_val, reverse=order == "descending")


def _same_order(v):
    """The list, with decimals equal in value free to stand in either order."""
    runs = []
    for s in v:
        q = _val(s)
        if runs and runs[-1][0] == q:
            runs[-1][1].append(s)
        else:
            runs.append([q, [s]])
    return [sorted(g) for _, g in runs]


def _by_tenths(xs):
    groups = {}
    for s in xs:
        groups.setdefault((_val(s) * 10).__floor__(), []).append(s)
    return [groups[k] for k in sorted(groups)]


def _same_groups(v):
    """Groups in increasing or decreasing order, each group's decimals in any order."""
    g = [sorted(x) for x in v]
    return min(g, g[::-1], key=lambda x: str(x))


def _place_digits(q):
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


def _greatest(xs):
    top = max(_val(s) for s in xs)
    return next(s for s in xs if _val(s) == top)


RULES = {
    "dec_order": {
        "result": {
            "words": "every one of the decimals, each listed once, from least to greatest (ascending) or greatest to "
                     "least (descending); decimals equal in value may stand in either order",
            "run": _sorted,
            "same": _same_order,
        },
        "greatest": {
            "words": "the greatest of the decimals",
            "run": _greatest,
            "same": _same_num,
        },
        "by_tenths": {
            "words": "the decimals sorted by their ones and tenths alone: groups of the decimals that have the same "
                     "whole part and the same tenths digit, the groups from least to greatest or greatest to least, "
                     "the decimals within a group in any order",
            "run": _by_tenths,
            "same": _same_groups,
        },
        "place_to_compare": {
            "words": "for two decimals, the largest place (hundreds, tens, ones, tenths, hundredths) in which their "
                     "digits differ, the place whose digits decide which is greater; \"none\" if no place differs",
            "run": _first_difference,
        },
        "in_order": {
            "words": "the decimals, each listed once, in the order asked (ascending or descending); decimals equal in "
                     "value may stand in either order",
            "run": _sorted,
            "same": _same_order,
        },
    },
}
