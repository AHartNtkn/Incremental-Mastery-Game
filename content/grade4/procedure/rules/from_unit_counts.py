"""Grade 4: from_unit_counts's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Counts of place-value units are a record keyed by each unit's value,
{"10000": 2, "1000": 3}, the way the subject's `counts` givens are. The skill's one step is the whole skill (the
counts written as one number), so the step is checked by the result rule.
"""
from fractions import Fraction as _F


def _value(counts):
    if not isinstance(counts, dict) or not counts:
        raise ValueError(counts)
    q = sum(_F(u) * c for u, c in counts.items())
    if q.denominator == 1:
        return int(q)
    s = f"{float(q):.6f}".rstrip("0")
    if _F(s) != q:
        raise ValueError(q)
    return s


RULES = {
    "from_unit_counts": {
        "result": {
            "words": "the number the counts make, written with digits: each count times its unit's value, added",
            "run": lambda counts: _value(counts),
        },
    },
}
