"""Grade 4: equiv_many's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", as the problems write it; the fractions
found are a list, in any order. Every step of the skill's solutions is a step of equiv_scale, so the skill has only
its result.
"""
import re as _re


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(f"not a fraction: {x!r}")
    return int(m[1]), int(m[2])


def _check(result, x, k):
    if not isinstance(result, list) or len(result) != k:
        return False
    n, d = _frac(x)
    got = [_frac(r) for r in result]
    return all(a * d == n * b and (a, b) != (n, d) for a, b in got) and len(set(got)) == k


RULES = {
    "equiv_many": {
        "result": {
            "words": "k fractions, no two written alike and none written as the fraction itself, each with the same "
                     "value as the fraction (any such k are right, in any order)",
            "check": _check,
        },
    },
}
