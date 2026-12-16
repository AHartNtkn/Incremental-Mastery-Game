"""Grade 4: pattern_next_from_terms's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Numbers are whole numbers. How a pattern changes from one term to the next, where that is one place's count going
up or down, is a record {the place's value: how much its count changes} ({"100000": -1}: down 1 hundred thousand).
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, int):
        raise ValueError(v)
    return v


def _difference(terms):
    if len(terms) < 2:
        raise ValueError("fewer than two terms")
    ds = {_whole(b) - _whole(a) for a, b in zip(terms, terms[1:])}
    if len(ds) != 1:
        raise ValueError("the terms don't change by one amount")
    return ds.pop()


def _change(terms):
    d = _difference(terms)
    if d == 0:
        raise ValueError("the terms don't change")
    p = 1
    while d % (10 * p) == 0:
        p *= 10
    if abs(d) >= 10 * p:
        raise ValueError("more than one place changes")
    return {str(p): d // p}


RULES = {
    "pattern_next_from_terms": {
        "result": {
            "words": "the term after the last: the last term changed by the amount each term differs from the one "
                     "before it (the same amount all along)",
            "run": lambda terms: terms[-1] + _difference(terms),
        },
        "change": {
            "words": "how the terms change from each to the next, where one place's count changes by the same "
                     "amount each time and the other places stay the same: that place and how much its count "
                     "changes (less than 0 for going down)",
            "run": _change,
        },
    },
}
