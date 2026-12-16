"""Grade 4: equiv_any's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", as the problems write it. Every step of
the skill's solutions is a step of another skill (equiv_scale, equiv_reduce), so the skill has only its result.
"""
import re as _re


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(f"not a fraction: {x!r}")
    return int(m[1]), int(m[2])


def _other_equal(r, x):
    (a, b), (n, d) = _frac(r), _frac(x)
    return a * d == n * b and (a, b) != (n, d)


def _check(result, x):
    rs = result if isinstance(result, list) else [result]
    return bool(rs) and all(_other_equal(r, x) for r in rs) and len({_frac(r) for r in rs}) == len(rs)


RULES = {
    "equiv_any": {
        "result": {
            "words": "a fraction with the same value as the fraction but a different numerator and denominator (any "
                     "such fraction is right; several different ones are right too)",
            "check": _check,
        },
    },
}
