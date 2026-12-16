"""Grade 4: mixed_order's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: numbers as
strings as written (decimals "0.40", fractions "16/10", mixed numbers "1 81/100", counts of a place-value unit "3
tenths", "1 and 56 hundredths"), whole numbers as numbers; a list of numbers as a list; numbers put into groups as a
list of lists; a comparison as "<", "=" or ">", the first number against the second.
"""
import re
from fractions import Fraction as _F

_UNITS = {"tenth": 10, "tenths": 10, "hundredth": 100, "hundredths": 100}
_DEC = re.compile(r"^\d+(\.\d+)?$")
_FRAC = re.compile(r"^(?:(\d+)\s+)?(\d+)/(\d+)$")
_WORDS = re.compile(r"^(?:(\d+)\s+and\s+)?(\d+)\s+(tenths?|hundredths?)$")


def _val(v):
    """The exact value of a number written as a whole number, decimal, fraction, mixed number, or a count of tenths
    or hundredths (with a whole number before it and "and")."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return _F(v)
    s = v.strip()
    if _DEC.match(s):
        return _F(s)
    m = _FRAC.match(s)
    if m:
        return int(m[1] or 0) + _F(int(m[2]), int(m[3]))
    m = _WORDS.match(s)
    if m:
        return int(m[1] or 0) + _F(int(m[2]), _UNITS[m[3]])
    raise ValueError(v)


def _dec(q, places=None):
    """q as a decimal with the given number of places, or as few as it needs (none for a whole number)."""
    if places is None:
        places = next(p for p in range(3) if (q * 10 ** p).denominator == 1)
    n = q * 10 ** places
    if n.denominator != 1:
        raise ValueError(q)
    n = int(n)
    if places == 0:
        return str(n)
    s = str(n).rjust(places + 1, "0")
    return s[:-places] + "." + s[-places:]


def _hundredths(x):
    n = _val(x) * 100
    if n.denominator != 1:
        raise ValueError(x)
    return f"{int(n)} hundredths"


def _runs(v):
    """A list by the values in it, in order: numbers equal in value may stand in either order."""
    runs = []
    for s in v:
        q = _val(s)
        if runs and runs[-1][0] == q:
            runs[-1][1].append(s)
        else:
            runs.append([q, [s]])
    return runs


def _same_values(v):
    """A list by its values alone, in order."""
    return [[str(q), len(g)] for q, g in _runs(v)]


def _same_written(v):
    """A list as written, numbers equal in value free to stand in either order."""
    return [sorted(map(str, g)) for _, g in _runs(v)]


def _sorted(xs, order):
    if order not in ("ascending", "descending"):
        raise ValueError(order)
    return sorted(xs, key=_val, reverse=order == "descending")


def _group(xs, key):
    groups = {}
    for s in xs:
        groups.setdefault(key(_val(s)), []).append(s)
    return [groups[k] for k in sorted(groups)]


def _same_groups(v):
    """Groups in increasing or decreasing order, each group's numbers in any order."""
    g = [sorted(map(str, x)) for x in v]
    return min(g, g[::-1], key=str)


def _compare(x, y):
    a, b = _val(x), _val(y)
    return "<" if a < b else "=" if a == b else ">"


def _as_given(ordered, xs, order=None):
    """Each number of the ordered list (first put in the order asked, where one is) replaced by the number of xs
    equal to it in value, each of xs used once."""
    if order is not None:
        ordered = _sorted(ordered, order)
    left = list(xs)
    out = []
    for o in ordered:
        q = _val(o)
        i = next(i for i, x in enumerate(left) if _val(x) == q)
        out.append(left.pop(i))
    if left:
        raise ValueError(left)
    return out


def _ends(xs):
    """The tenth at or just below the least number and the tenth at or just above the greatest."""
    lo, hi = min(map(_val, xs)), max(map(_val, xs))
    return [_dec(_F(int(lo * 10 // 1), 10)), _dec(_F(-int(-hi * 10 // 1), 10))]


def _locate(line, x):
    """How many hundredths marks x lies to the right of the line's left end."""
    lo, hi = _val(line[0]), _val(line[1])
    q = _val(x)
    n = (q - lo) * 100
    if not lo <= q <= hi or n.denominator != 1:
        raise ValueError(x)
    return int(n)


def _read_line(marks, order):
    """The numbers marked on the line, left to right for ascending, right to left for descending."""
    if order not in ("ascending", "descending"):
        raise ValueError(order)
    return sorted(marks, key=lambda k: marks[k], reverse=order == "descending")


def _as_decimal(x):
    return [_dec(_val(y)) for y in x] if isinstance(x, list) else _dec(_val(x))


RULES = {
    "mixed_order": {
        "result": {
            "words": "every one of the numbers, each listed once, from least to greatest (ascending) or greatest to "
                     "least (descending); numbers equal in value may stand in either order, and each may be written "
                     "in any form of the same value",
            "run": _sorted,
            "same": _same_values,
        },
        "two_places": {
            "words": "the number written as a decimal with two places after the point (tenths and hundredths)",
            "run": lambda x: _dec(_val(x), 2),
        },
        "as_decimal": {
            "words": "the number, or each number of a list in its place, written as a decimal with as few places "
                     "after the point as it needs",
            "run": _as_decimal,
        },
        "as_hundredths": {
            "words": "the number written as a count of hundredths",
            "run": _hundredths,
        },
        "by_ones": {
            "words": "the numbers put into groups by their whole part: one group for each whole part, the groups from "
                     "least to greatest or greatest to least, the numbers within a group in any order",
            "run": lambda xs: _group(xs, lambda q: q // 1),
            "same": _same_groups,
        },
        "by_tenths": {
            "words": "the numbers put into groups by their whole part and tenths digit together: one group for each, "
                     "the groups from least to greatest or greatest to least, the numbers within a group in any order",
            "run": lambda xs: _group(xs, lambda q: (q * 10) // 1),
            "same": _same_groups,
        },
        "compare": {
            "words": "the first number against the second: \"<\" if it is less, \"=\" if they are equal, \">\" if it "
                     "is greater",
            "run": _compare,
        },
        "greatest_first": {
            "words": "the numbers, each listed once, from greatest to least; numbers equal in value in either order",
            "run": lambda xs: _sorted(xs, "descending"),
            "same": _same_written,
        },
        "as_given": {
            "words": "the ordered list (first put in the order asked, where the step works on one) with each number "
                     "replaced by the number of the given list equal to it in value, each given number used once",
            "run": _as_given,
            "same": _same_written,
        },
        "line_ends": {
            "words": "the two ends of a number line that holds all the numbers: the tenth at or just below the least "
                     "number and the tenth at or just above the greatest, each written as a decimal",
            "run": _ends,
        },
        "locate": {
            "words": "where the number lies on a number line marked in hundredths: how many hundredths marks it is to "
                     "the right of the line's left end",
            "run": _locate,
        },
        "read_line": {
            "words": "the numbers marked on the line, read from left to right (fewest marks from the left end first) "
                     "for ascending, or from right to left for descending",
            "run": _read_line,
        },
    },
}
