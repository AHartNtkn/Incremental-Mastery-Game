"""Grade 4: equiv_show's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d", a sum of fractions "1/12 + 1/12", as the
problems write them. Every step of the skill's solutions is a step of another skill (equiv_with_denominator,
frac_add_like, equiv_reduce), so the skill has only its result.
"""
import re as _re
from fractions import Fraction as _F


def _frac(x):
    m = _re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", str(x))
    if not m or int(m[2]) == 0:
        raise ValueError(f"not a fraction: {x!r}")
    return int(m[1]), int(m[2])


def _value(x):
    """The value of a fraction or of a sum of fractions."""
    return sum((_F(*_frac(t)) for t in str(x).split("+")), _F(0))


def _show(x, y):
    if _value(x) != _value(y):
        raise ValueError(f"{x} and {y} aren't equal")
    return y


RULES = {
    "equiv_show": {
        "result": {
            "words": "x rewritten, by cutting its units into equal smaller ones or grouping them into larger ones, "
                     "until it is written as y: the demonstration ends at y itself",
            "run": _show,
            "same": _frac,
        },
    },
}
