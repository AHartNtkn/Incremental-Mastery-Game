"""Grade 4: from_expanded's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number's counts of place-value units are a record keyed by each
unit's value, {"1000": 8, "100": 5}, the way the subject's `counts` givens are.
"""


def _counts(terms):
    """Each term, a digit times a place value, as a count of that place value; the places between the largest and
    the ones that no term fills hold 0."""
    out = {}
    for t in terms:
        if isinstance(t, bool) or not isinstance(t, int) or t < 0:
            raise ValueError(t)
        if t == 0:
            continue
        p = 10 ** (len(str(t)) - 1)
        if t % p or str(p) in out:
            raise ValueError(f"{t} is not one digit's value in a place of its own")
        out[str(p)] = t // p
    if not out:
        raise ValueError(terms)
    top = max(int(p) for p in out)
    return {str(10 ** k): out.get(str(10 ** k), 0) for k in range(len(str(top)) - 1, -1, -1)}


RULES = {
    "from_expanded": {
        "result": {
            "words": "the number the terms make, written with digits: their sum",
            "run": lambda terms: sum(terms),
        },
        "counts": {
            "words": "each term, one digit's value, read as a count of its place-value unit (the digit), with 0 "
                     "for each place between the largest and the ones that no term fills",
            "run": _counts,
            "same": lambda v: {p: c for p, c in v.items() if c},
        },
    },
}
