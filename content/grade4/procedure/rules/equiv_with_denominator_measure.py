"""Grade 4: equiv_with_denominator_measure's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Values are written as in equiv_with_denominator's rules: a fraction
"n/d", a mixed number "w n/d", an amount's unit after it; none is null. The method's steps are all other skills'
(measuring in the smaller unit, the ratio of the units, a whole number times a unit fraction), so it has only its
result rule.
"""
import re
from fractions import Fraction as _F

_NUM = re.compile(r"\s*(?:(\d+)\s+)?(\d+)\s*/\s*(\d+)\s*(.*?)\s*$")
_WHOLE = re.compile(r"\s*(\d+)\s*(.*?)\s*$")


def _parts(x):
    """A fraction, mixed number or whole number, as written, as (whole, numerator, denominator, unit)."""
    if isinstance(x, bool):
        raise ValueError(x)
    if isinstance(x, int):
        return 0, x, 1, ""
    m = _NUM.fullmatch(str(x))
    if m:
        if int(m.group(3)) == 0:
            raise ValueError(x)
        return int(m.group(1) or 0), int(m.group(2)), int(m.group(3)), m.group(4)
    m = _WHOLE.fullmatch(str(x))
    if not m:
        raise ValueError(x)
    return 0, int(m.group(1)), 1, m.group(2)


def _mixed(x):
    return bool(_NUM.fullmatch(str(x)) and _NUM.fullmatch(str(x)).group(1))


def _write(w, n, d, unit, mixed):
    s = f"{w} {n}/{d}" if mixed else f"{n}/{d}"
    return f"{s} {unit}" if unit else s


def _with_denominator(x, d):
    """x's fraction rewritten with denominator d (a mixed number keeps its whole number); None where there is none."""
    w, n, e, unit = _parts(x)
    if (n * d) % e:
        return None
    return _write(w, n * d // e, d, unit, _mixed(x))


def _same(v):
    """A fraction as (value, denominator, unit): a mixed number and the fraction it makes, with the same denominator,
    are the same answer; several answers that are all one are that one."""
    vals = v if isinstance(v, list) else [v]
    out = set()
    for x in vals:
        if x is None:
            out.add("none")
            continue
        w, n, e, unit = _parts(x)
        q = _F(w) + _F(n, e)
        out.add(f"{q.numerator}/{q.denominator}|{e}|{unit}")
    return sorted(out)


def _takes(x, d):
    """Only where the target denominator is how many of a smaller unit make one of the unit: 10, 100 or 1,000."""
    _parts(x)
    return d in (10, 100, 1000)


RULES = {
    "equiv_with_denominator_measure": {
        "result": {
            "words": "the fraction equal to the given one with exactly the target denominator (a mixed number keeps its "
                     "whole number and an amount keeps its unit), or none where the target denominator times the "
                     "numerator is not a whole-number multiple of the denominator",
            "run": _with_denominator,
            "same": _same,
            "takes": _takes,
        },
    },
}
