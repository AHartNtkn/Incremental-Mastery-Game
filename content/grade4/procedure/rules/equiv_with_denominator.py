"""Grade 4: equiv_with_denominator's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d" and a mixed number "w n/d", as the problems
write them, with an amount's unit after it where it has one ("8/10 m"); "no fraction with that denominator is equal to
it" is null. A yes/no is true/false. A whole number and a fraction that make an amount together are the
list [whole, fraction].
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


def _factor(x, d):
    e = _parts(x)[2]
    if e % d == 0:
        return e // d
    if d % e == 0:
        return d // e
    raise ValueError("neither denominator is a whole-number multiple of the other")


def _direct(x, d):
    e = _parts(x)[2]
    return d % e == 0 or e % d == 0


def _divides(n, k):
    return n % k == 0


def _count_units(x, unit):
    _, n, e, _ = _parts(x)
    _, un, ud, _ = _parts(unit)
    if _F(un, ud) != _F(1, e):
        raise ValueError("unit is not the fraction's unit fraction")
    return f"{n * un}/{ud}"


def _assemble(n, d):
    return f"{n}/{d}"


def _split(x):
    w, n, d, unit = _parts(x)
    if unit:
        raise ValueError("an amount with a unit")
    whole, rest = w + n // d, n % d
    if whole == 0 or rest == 0:
        raise ValueError("not a whole number and a fraction")
    return [whole, f"{rest}/{d}"]


RULES = {
    "equiv_with_denominator": {
        "result": {
            "words": "the fraction equal to the given one with exactly the target denominator (a mixed number keeps its "
                     "whole number and an amount keeps its unit), or none where the target denominator times the "
                     "numerator is not a whole-number multiple of the denominator",
            "run": _with_denominator,
            "same": _same,
        },
        "factor": {
            "words": "the fraction's denominator and the target denominator: the number one of them is multiplied by "
                     "to make the other",
            "run": _factor,
        },
        "direct": {
            "words": "the fraction and the target denominator: whether the target is a whole-number multiple of the "
                     "fraction's denominator or divides it exactly, so that numerator and denominator can be scaled "
                     "straight to it",
            "run": _direct,
        },
        "divides": {
            "words": "a numerator and the number the denominator is divided by: whether the numerator divided by it "
                     "is a whole number",
            "run": _divides,
        },
        "count_units": {
            "words": "a fraction, and its unit fraction written with the target denominator: the fraction's numerator "
                     "times that numerator, over the target denominator",
            "run": _count_units,
        },
        "assemble": {
            "words": "the new numerator and the new denominator: the fraction they make",
            "run": _assemble,
        },
        "split": {
            "words": "a fraction greater than 1 that is not a whole number: the whole number its whole units make and "
                     "the fraction of the same unit left over, in that order",
            "run": _split,
        },
    },
}
