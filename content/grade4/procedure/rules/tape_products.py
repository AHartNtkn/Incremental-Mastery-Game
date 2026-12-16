"""Grade 4: tape_products's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A tape is written the way the problems' givens write it: {"whole": how
many of its equal parts make 1, "groups": how many parts each bracket holds}. A fraction is "n/d"; a whole number
times a unit fraction is "k × 1/d", the way as_whole_times_unit writes it; a sum is the list of its terms, in any
order.
"""
import re


def _term(t):
    m = re.fullmatch(r"(\d+)/(\d+)", str(t).strip())
    if not m or int(m.group(2)) == 0:
        raise ValueError(t)
    return int(m.group(1)), int(m.group(2))


def _products(terms):
    return [f"{n} × 1/{d}" for n, d in map(_term, terms)]


def _result(tape):
    d = tape["whole"]
    if isinstance(d, bool) or not isinstance(d, int) or d <= 0:
        raise ValueError(tape)
    return [f"{g} × 1/{d}" for g in tape["groups"]]


def _same(v):
    return sorted(re.sub(r"\s+", " ", str(t).strip()) for t in v)


RULES = {
    "tape_products": {
        "result": {
            "words": "the total as a sum with one term per bracket, each term the number of parts the bracket holds "
                     "times the unit fraction (1 over how many parts make 1)",
            "run": _result,
            "same": _same,
        },
        "products": {
            "words": "each term of a sum of fractions written as its numerator times the unit fraction of its "
                     "denominator: \"k × 1/d\"",
            "run": _products,
            "same": _same,
        },
    },
}
