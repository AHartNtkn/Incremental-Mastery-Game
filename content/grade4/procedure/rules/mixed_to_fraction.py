"""Grade 4: mixed_to_fraction's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d" and a mixed number "w n/d", as the
problems' givens write them; a whole number is a number.
"""
import re as _re


def _mixed(x):
    """A mixed number "w n/d" (or a fraction "n/d") as (w, n, d)."""
    m = _re.fullmatch(r"\s*(?:(\d+)\s+)?(\d+)/(\d+)\s*", str(x))
    if not m or int(m[3]) == 0:
        raise ValueError(f"not a mixed number: {x!r}")
    return int(m[1] or 0), int(m[2]), int(m[3])


def _to_fraction(x):
    w, n, d = _mixed(x)
    return f"{w * d + n}/{d}"


def _whole_over(w, d):
    if isinstance(w, bool) or not isinstance(w, int) or isinstance(d, bool) or not isinstance(d, int) or d < 1:
        raise ValueError((w, d))
    return f"{w * d}/{d}"


RULES = {
    "mixed_to_fraction": {
        "result": {
            "words": "the mixed number as a single fraction over its own denominator: the whole number times the "
                     "denominator, plus the numerator, over the denominator",
            "run": _to_fraction,
            "same": lambda v: _re.sub(r"\s+", "", str(v)),
        },
        "whole_part": {
            "words": "the whole number part written as a fraction over the fraction part's denominator: the whole "
                     "number times the denominator, over the denominator",
            "run": _whole_over,
        },
    },
}
