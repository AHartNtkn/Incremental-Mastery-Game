"""Grade 4: as_whole_times_unit_decompose's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d"; a sum of fractions "1/4 + 1/4 + 1/4"; a
whole number times a unit fraction "k × 1/d", as the problems write them. The fraction is first written as a sum of
its unit fractions (a step of another skill); the method's own step counts them.
"""
import re


def _frac(t):
    m = re.fullmatch(r"(\d+)/(\d+)", t.strip())
    if not m or int(m.group(2)) == 0:
        raise ValueError(t)
    return int(m.group(1)), int(m.group(2))


def _count(x):
    terms = [_frac(t) for t in str(x).split("+")]
    if any(p != (1, terms[0][1]) for p in terms):
        raise ValueError("not copies of one unit fraction")
    return f"{len(terms)} × 1/{terms[0][1]}"


def _result(x):
    n, d = _frac(str(x))
    return f"{n} × 1/{d}"


def _same(v):
    return re.sub(r"\s+", " ", str(v).strip())


RULES = {
    "as_whole_times_unit_decompose": {
        "result": {
            "words": "the fraction as its numerator times the unit fraction of its denominator",
            "run": _result,
            "same": _same,
        },
        "count_units": {
            "words": "a sum of copies of one unit fraction as the number of copies times that unit fraction",
            "run": _count,
            "same": _same,
        },
    },
}
