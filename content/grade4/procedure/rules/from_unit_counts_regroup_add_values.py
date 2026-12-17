"""Grade 4: from_unit_counts_regroup_add_values's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Counts of place-value units are a record keyed by each unit's value,
{"1000": 4, "10": 30}, the way the subject's `counts` givens are. The method has no steps of its own: what each count
is worth and their sum are other skills' steps.
"""
from fractions import Fraction as _F


def _value(counts):
    if not isinstance(counts, dict) or not counts:
        raise ValueError(counts)
    q = sum(_F(u) * c for u, c in counts.items())
    if q.denominator != 1:
        raise ValueError(q)
    return int(q)


RULES = {
    "from_unit_counts_regroup_add_values": {
        "result": {
            "words": "the number the counts make, written with digits: each count times its unit's value, added",
            "run": lambda counts: _value(counts),
        },
    },
}
