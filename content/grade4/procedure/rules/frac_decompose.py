"""Grade 4: frac_decompose's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d" as written (not reduced), a mixed number
"w n/d"; a sum is written as the list of its terms (["2/4", "3/4"], [1, "1/4"]; a sum written out, "2/4 + 3/4", is
read the same way). Where a problem asks for several ways, its result is the list of them. Two ways are different
when their terms, as written, differ other than in order.
"""
import re
from fractions import Fraction as _F


def _term(t):
    """A whole number, fraction "n/d" or mixed number "w n/d" as (exact value, denominator as written or None)."""
    if isinstance(t, bool):
        raise ValueError(t)
    if isinstance(t, int):
        if t < 0:
            raise ValueError(t)
        return _F(t), None
    s = str(t).strip()
    m = re.fullmatch(r"(\d+)(?:\s+(\d+)/(\d+))?", s) or re.fullmatch(r"()(\d+)/(\d+)", s)
    if not m:
        raise ValueError(t)
    w, n, d = m.groups()
    if n is None:
        return _F(int(w)), None
    if int(d) == 0:
        raise ValueError(t)
    return (int(w) if w else 0) + _F(int(n), int(d)), int(d)


def _terms(v):
    """A sum, written "a + b + c" or as a list of its terms, as its terms' strings."""
    ts = v if isinstance(v, list) else str(v).split("+")
    out = [re.sub(r"\s+", " ", str(t).strip()) for t in ts]
    for t in out:
        _term(t)
    return out


def _value(v):
    return sum((_term(t)[0] for t in _terms(v)), _F(0))


def _denominator(v):
    """The one denominator a number's fraction parts are written with, or None for a whole number."""
    ds = {_term(t)[1] for t in _terms(v)} - {None}
    if len(ds) > 1:
        raise ValueError(v)
    return ds.pop() if ds else None


def _is_split(s, x, d=None, k=None):
    """s is x written as a sum of two or more terms (k of them where k is given), each a whole number or a fraction
    (or mixed number) with one denominator: d where given, else x's own where x has one."""
    ts = _terms(s)
    if len(ts) < 2 or (k is not None and len(ts) != k) or _value(ts) != _value(x):
        return False
    want = d if d is not None else _denominator(x)
    ds = {_term(t)[1] for t in ts} - {None}
    if k is not None and any(_term(t)[1] is None for t in ts):
        return False
    return len(ds) <= 1 and (want is None or ds <= {want})


def _units_only(s, x, smaller_than):
    """s is x as a sum of copies of one unit fraction smaller than 1/smaller_than."""
    ts = _terms(s)
    if len(ts) < 2 or _value(ts) != _value(x) or len(set(ts)) != 1:
        return False
    m = re.fullmatch(r"1/(\d+)", ts[0])
    if not m:
        return False
    return smaller_than is not None and int(m.group(1)) > smaller_than


def _way(s, x, d=None, k=None, many=False):
    if k is not None:
        return _is_split(s, x, k=k)
    if d is not None:
        return _is_split(s, x, d=d)
    if many:  # several ways, each in one unit smaller than x's own
        return _units_only(s, x, smaller_than=_denominator(x))
    return _is_split(s, x)


def _result_check(result, x, d=None, k=None, m=None):
    """One way, or, where m is given, a list of m different ways."""
    if m is None:
        return _way(result, x, d, k)
    if not isinstance(result, list) or len(result) != m or not all(isinstance(r, (str, list)) for r in result):
        return False
    if len({tuple(sorted(_terms(r))) for r in result}) != m:
        return False
    return all(_way(r, x, d, k, many=True) for r in result)


def _rename_whole(terms):
    """Each term that is a whole number of wholes, written as that whole number."""
    out = []
    for t in _terms(terms):
        q, _ = _term(t)
        out.append(int(q) if q.denominator == 1 else t)
    return out


def _same_sum(v):
    return _terms(v)


_RESULT = {
    "words": "the number written as a sum of two or more fractions with its denominator (a whole number may stand "
             "for a whole) whose values add to it; where a denominator is named, with that denominator; where a "
             "count of terms is named, that many fractions with one denominator; where several ways are asked for "
             "and no denominator is named, each way copies of one unit fraction smaller than the number's own; "
             "any such sum counts, and several ways must differ in their terms",
    "check": _result_check,
}

RULES = {
    "frac_decompose": {
        "result": _RESULT,
        "split": {
            "words": "the number as a sum of two or more terms whose values add to it, each a fraction with its "
                     "denominator (or the denominator named) or a whole number; where a count of terms is named, "
                     "that many fractions; any such sum counts",
            "check": lambda result, x, d=None, k=None: _is_split(result, x, d=d, k=k),
        },
        "rename_whole": {
            "words": "the same sum with each term that makes a whole number of wholes written as that whole number",
            "run": _rename_whole,
            "same": _same_sum,
        },
    },
}
