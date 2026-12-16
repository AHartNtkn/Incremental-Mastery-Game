"""Grade 4: equiv_fix's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", a claimed equality "a/b = c/d", as the
problems write them; whether it holds is true or false. Where it doesn't hold, the answer is false together with a
right-hand side that makes it true (or several), in any order.
"""
import re as _re


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(f"not a fraction: {x!r}")
    return int(m[1]), int(m[2])


def _sides(statement):
    parts = str(statement).split("=")
    if len(parts) != 2:
        raise ValueError(f"not an equality: {statement!r}")
    return _frac(parts[0]), _frac(parts[1])


def _eq(f, g):
    return f[0] * g[1] == g[0] * f[1]


def _fixes(r, left, right):
    """A right-hand side that makes it true: equal to the left side, keeping the claimed right side's numerator or
    its denominator."""
    f = _frac(r)
    return _eq(f, left) and (f[0] == right[0] or f[1] == right[1])


def _result(result, statement):
    left, right = _sides(statement)
    if _eq(left, right):
        return result is True
    if not isinstance(result, list) or [r for r in result if isinstance(r, bool)] != [False]:
        return False
    rest = [r for r in result if not isinstance(r, bool)]
    return bool(rest) and all(_fixes(r, left, right) for r in rest)


def _verdict(found, right):
    return _eq(_frac(found), _frac(right))


RULES = {
    "equiv_fix": {
        "result": {
            "words": "true if the two fractions have the same value; if not, false, and a right-hand side that makes "
                     "it true: a fraction equal to the left-hand side that keeps the claimed right side's denominator "
                     "or its numerator",
            "check": _result,
        },
        "verdict": {
            "words": "with a fraction found equal to the left-hand side: true if it has the same value as the claimed "
                     "right-hand side, false if not",
            "run": _verdict,
        },
    },
}
