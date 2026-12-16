"""Grade 4: pattern_terms's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A pattern's terms are a list of whole numbers, first term first.
"""


def _whole(v):
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ValueError(v)
    return v


def _terms(start, step, k):
    return [_whole(start) + i * _whole(step) for i in range(_whole(k))]


def _rows(start, step):
    if _whole(step) == 0 or _whole(start) % step:
        raise ValueError("the first term is not a whole number of rows of that many squares")
    return [start // step, step]


def _collect(first, rest, k):
    if not isinstance(rest, list):
        raise ValueError(rest)
    return ([_whole(first)] + [_whole(t) for t in rest])[:_whole(k)]


RULES = {
    "pattern_terms": {
        "result": {
            "words": "the first k terms of the pattern, in order: the first term, then each term the fixed amount "
                     "more than the one before",
            "run": _terms,
        },
        "rows": {
            "words": "the first term drawn as a rectangle of rows, each row as many squares as the pattern grows by, "
                     "so that each later term adds one row: [how many rows, how many squares in a row]",
            "run": _rows,
        },
        "terms": {
            "words": "the terms written as one list in order: the first term followed by the later terms found, "
                     "k terms in all",
            "run": _collect,
        },
    },
}
