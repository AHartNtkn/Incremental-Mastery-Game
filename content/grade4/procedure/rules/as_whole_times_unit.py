"""Grade 4: as_whole_times_unit's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d"; a whole number times a unit fraction is
written "k × 1/d", and a sum of fractions "1/4 + 1/4 + 1/4", as the problems write them.
"""
import re


def _units(x):
    """A fraction "n/d", or a sum of copies of one unit fraction, as (count of the unit fraction, d)."""
    terms = [t.strip() for t in str(x).split("+")]
    pairs = []
    for t in terms:
        m = re.fullmatch(r"(\d+)/(\d+)", t)
        if not m or int(m.group(2)) == 0:
            raise ValueError(x)
        pairs.append((int(m.group(1)), int(m.group(2))))
    if len(pairs) == 1:
        return pairs[0]
    if any(p != (1, pairs[0][1]) for p in pairs):
        raise ValueError(x)
    return len(pairs), pairs[0][1]


def _as_times_unit(x):
    n, d = _units(x)
    return f"{n} × 1/{d}"


def _same(v):
    return re.sub(r"\s+", " ", str(v).strip())


RULES = {
    "as_whole_times_unit": {
        "result": {
            "words": "the fraction as its numerator times the unit fraction of its denominator",
            "run": _as_times_unit,
            "same": _same,
        },
        "count_units": {
            "words": "a fraction, or a sum of copies of one unit fraction, as the number of those unit fractions "
                     "times the unit fraction (for a fraction: its numerator times one over its denominator)",
            "run": _as_times_unit,
            "same": _same,
        },
    },
}
