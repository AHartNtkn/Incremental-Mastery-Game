"""Grade 4: groups_total's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Numbers are written the way the givens write them: whole numbers,
fractions ("3/4", denominator as given), mixed numbers ("3 1/2") and amounts with units ("3 cm"). A multiplication
set up for a later step is written as what it works on: [[k, w], [k, f]] for k times a whole part and a fraction
part; [[k, a], b] for k times a/b worked out as (k × a)/b, and [[k, a], "cm"] for k times a cm worked out as
(k × a) cm.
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


def _amount(v):
    """(the number, its unit or "") of a number or an amount with one unit."""
    if isinstance(v, str):
        m = _re.fullmatch(r"\s*([\d,]+(?:\.\d+)?(?: \d+/\d+)?|\d+/\d+)\s+([A-Za-z][A-Za-z ]*?)\s*", v)
        if m:
            return _num(m[1]), m[2]
    return _num(v), ""


def _frac(v):
    """(numerator, denominator) of a fraction written "a/b"."""
    m = _re.fullmatch(r"(\d+)/(\d+)", v.strip()) if isinstance(v, str) else None
    if not m or int(m[2]) == 0:
        raise ValueError(v)
    return int(m[1]), int(m[2])


def _k(k):
    if isinstance(k, bool) or not isinstance(k, int) or k < 0:
        raise ValueError(k)
    return k


def _result(k, x):
    q, u = _amount(x)
    t = _k(k) * q
    if not u:
        return _out(t)
    if t.denominator != 1:
        raise ValueError(t)
    return f"{int(t):,} {u}"


def _same(v):
    q, u = _amount(v)
    return [str(q), u]


def _mixed_parts(x):
    """[whole part, fraction part] of a mixed number, written "w a/b" or already as [w, "a/b"]."""
    if isinstance(x, list) and len(x) == 2:
        w, f = x
    else:
        m = _re.fullmatch(r"(\d+) (\d+/\d+)", x.strip()) if isinstance(x, str) else None
        if not m:
            raise ValueError(x)
        w, f = int(m[1]), m[2]
    a, b = _frac(f)
    if isinstance(w, bool) or not isinstance(w, int) or not 0 < a < b:
        raise ValueError(x)
    return w, f


def _distribute(k, x):
    w, f = _mixed_parts(x)
    return [[_k(k), w], [k, f]]


def _split_mixed(k, x):
    w, f = _mixed_parts(x)
    return [_k(k), [w, f]]


def _as_wholes(k, x):
    a, b = _frac(x)
    whole, rest = divmod(_k(k) * a, b)
    return [1] * whole + ([f"{rest}/{b}"] if rest else [])


def _setup(k, x):
    if isinstance(x, str) and _re.fullmatch(r"\d+/\d+", x.strip()):
        a, b = _frac(x)
        return [[_k(k), a], b]
    q, u = _amount(x)
    if not u or q.denominator != 1:
        raise ValueError(x)
    return [[_k(k), int(q)], u]


def _compute(factors, of):
    if not isinstance(factors, list) or len(factors) != 2:
        raise ValueError(factors)
    p = factors[0] * factors[1]
    if isinstance(of, int) and not isinstance(of, bool):
        return f"{p}/{of}"
    if isinstance(of, str):
        return f"{p:,} {of}"
    raise ValueError(of)


def _count_parts(k, x):
    a, b = _frac(x)
    return f"{_k(k) * a}/{b}"


def _unit_fraction_setup(k, x):
    a, b = _frac(x)
    return [_k(k), a, f"1/{b}"]


RULES = {
    "groups_total": {
        "result": {
            "words": "the total of k groups of size x: k times x, in any form equal to it (with x's unit, if it has "
                     "one)",
            "run": _result,
            "same": _same,
        },
        "distribute": {
            "words": "k times a mixed number, set up as k times its whole part plus k times its fraction part: "
                     "[[k, the whole part], [k, the fraction part]]",
            "run": _distribute,
        },
        "split_mixed": {
            "words": "k times a mixed number, with the mixed number written as the sum of its whole part and its "
                     "fraction part: [k, [the whole part, the fraction part]]",
            "run": _split_mixed,
        },
        "as_wholes": {
            "words": "k times a fraction, written as a list of the whole ones it makes (each 1) and the fraction "
                     "left over, in the fraction's denominator (left out when none is left)",
            "run": _as_wholes,
        },
        "repeated": {
            "words": "k groups of x written as a repeated addition: x listed k times",
            "run": lambda k, x: [x] * _k(k),
        },
        "setup": {
            "words": "k times an amount, set up as k times its number with its unit (or its denominator) kept: "
                     "[[k, the number], the unit (or denominator)]",
            "run": _setup,
        },
        "compute": {
            "words": "a multiplication set up with a unit or a denominator kept: the product of the two factors, "
                     "with that unit, or over that denominator",
            "run": _compute,
        },
        "count_parts": {
            "words": "k times a fraction a/b, counted as k times a parts of size 1/b: (k × a)/b",
            "run": _count_parts,
        },
        "unit_fraction_setup": {
            "words": "k times a fraction a/b, set up as k times a times the unit fraction 1/b: [k, a, 1/b]",
            "run": _unit_fraction_setup,
        },
    },
}
