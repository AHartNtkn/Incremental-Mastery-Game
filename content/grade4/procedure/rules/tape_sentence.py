"""Grade 4: tape_sentence's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A tape is written the way the problems' givens write it: {"whole": how
many of its equal parts make 1, "groups": how many parts each bracket holds}. A fraction is "n/d"; the fractions of
some brackets are the list of them, one per bracket; the equation writing the total as the sum of the brackets is
the list of its terms, in any order, or, where a solution adds the brackets to find it, the total it writes as their
sum. The result is the brackets' fractions followed by that equation; the brackets' fractions may be given in several
lists, some brackets at a time, or one at a time.
"""
import re
from fractions import Fraction as _F


def _count(v):
    if isinstance(v, bool) or not isinstance(v, int) or v <= 0:
        raise ValueError(v)
    return v


def _den(unit):
    m = re.fullmatch(r"1/(\d+)", str(unit).strip())
    if not m or int(m.group(1)) == 0:
        raise ValueError(unit)
    return int(m.group(1))


def _brackets(groups, whole=None, unit=None):
    if (whole is None) == (unit is None):
        raise ValueError("the denominator comes from the whole or from the unit fraction")
    d = _count(whole) if whole is not None else _den(unit)
    return [f"{_count(g)}/{d}" for g in groups]


def _result(tape):
    fr = _brackets(tape["groups"], whole=tape["whole"])
    return [fr, fr]


def _flat(v):
    return [x for p in v for x in (p if isinstance(p, list) else [p])]


def _val(v):
    """The value of a fraction "3/6", mixed number "1 1/5" or whole number, or of a list of terms, their sum."""
    if isinstance(v, int) and not isinstance(v, bool):
        return _F(v)
    if isinstance(v, list):
        return sum((_val(x) for x in v), _F(0))
    parts = str(v).split()
    if len(parts) == 2:
        return _F(int(parts[0])) + _val(parts[1])
    n, _, d = parts[0].partition("/")
    return _F(int(n), int(d or 1))


def _same(v):
    """[the brackets' fractions, the equation's total]: the brackets' fractions in one list whatever lists they are
    given in, order not mattering; the equation by the total it writes as the sum of the brackets."""
    return [sorted(map(str, _flat(v[:-1]))), str(_val(v[-1]))]


RULES = {
    "tape_sentence": {
        "result": {
            "words": "the fraction each bracket shows: the number of parts it holds over how many parts make 1; and "
                     "the equation writing the total as the sum of those fractions, as its terms",
            "run": _result,
            "same": _same,
        },
        "unit": {
            "words": "the unit fraction of a tape: 1 over how many equal parts make 1",
            "run": lambda whole: f"1/{_count(whole)}",
        },
        "brackets": {
            "words": "the fraction each bracket shows, one per bracket: the number of parts it holds over the "
                     "denominator (how many parts make 1, or the unit fraction's denominator)",
            "run": _brackets,
        },
        "bracket": {
            "words": "the fraction one bracket shows: its count of parts over the number of parts making 1",
            "run": lambda whole, count: f"{_count(count)}/{_count(whole)}",
        },
        "total": {
            "words": "how many units the brackets hold in all, as a fraction: the parts in every bracket added, over "
                     "the unit fraction's denominator",
            "run": lambda unit, groups: f"{sum(_count(g) for g in groups)}/{_den(unit)}",
        },
    },
}
